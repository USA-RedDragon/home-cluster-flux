const crypto = require('node:crypto');
const dns = require('node:dns/promises');
const http = require('node:http');
const { performance } = require('node:perf_hooks');
const { setTimeout: delay } = require('node:timers/promises');

const host = 'renovate-server.renovate-server.svc.cluster.local';
const rate = 200;
const duration = Number(process.argv[2] ?? 1200);
const timeoutMs = 1500;
const lanes = Array.from({ length: 8 }, () => ({
  agent: new http.Agent({ keepAlive: true, maxSockets: 1, maxFreeSockets: 1 }),
  busy: false,
}));
const body = '{}';
const counters = () => ({ attempted: 0, success: 0, failed: 0, connectErrors: 0,
  reused: 0, fallback: 0, missed: 0 });
const log = (record) => console.log(JSON.stringify(record));

async function main() {
  if (!process.env.WEBHOOK_SECRET || !Number.isInteger(duration) || duration < 1 || duration > 1200) {
    throw new Error('CONFIG');
  }
  const signature = `sha256=${crypto.createHmac('sha256', process.env.WEBHOOK_SECRET).update(body).digest('hex')}`;
  delete process.env.WEBHOOK_SECRET;
  const { address } = await dns.lookup(`${host}.`, { family: 4 });
  const wallStart = Math.ceil((Date.now() + 100) / 1000) * 1000;
  const monoStart = performance.now() + wallStart - Date.now();
  const time = () => wallStart + performance.now() - monoStart;
  const buckets = new Map();
  const totals = { fresh: counters(), retained: counters() };
  let lastOK = wallStart;
  let maxGapMs = 0;
  let finished = 0;
  let latestEnd = wallStart;
  let resolveDone;
  const done = new Promise((resolve) => { resolveDone = resolve; });
  log({ type: 'start', wallStart, duration, rate, timeoutMs });

  function dispatch(seq, scheduledMs) {
    const second = Math.floor(seq / rate);
    const bucket = buckets.get(second) ?? { pending: rate, successTimes: [],
      fresh: counters(), retained: counters(), maxDispatchLagMs: 0 };
    buckets.set(second, bucket);
    const mode = seq % 2 ? 'retained' : 'fresh';
    const lane = mode === 'retained' ? lanes[Math.floor(seq / 2) % lanes.length] : null;
    const fallback = Boolean(lane?.busy);
    const useLane = lane && !fallback;
    const startMs = time();
    const lag = Math.max(0, startMs - scheduledMs);
    bucket.maxDispatchLagMs = Math.max(bucket.maxDispatchLagMs, lag);
    let status = null;
    let settled = false;
    let stage = 'connect';
    let req;
    let timer;

    function finish(error = null) {
      if (settled) return;
      settled = true;
      clearTimeout(timer);
      if (useLane && req) useLane.busy = false;
      const endMs = time();
      latestEnd = Math.max(latestEnd, endMs);
      const reused = Boolean(req?.reusedSocket);
      for (const counts of [bucket[mode], totals[mode]]) {
        counts.attempted++;
        counts[error ? 'failed' : 'success']++;
        if (reused) counts.reused++;
        if (fallback) counts.fallback++;
        if (error && stage === 'connect') counts.connectErrors++;
        if (stage === 'scheduler') counts.missed++;
      }
      if (error) {
        log({ type: 'failure', seq, scheduledMs, startMs, endMs, mode, reused, fallback, status, stage, error });
      } else {
        maxGapMs = Math.max(maxGapMs, endMs - lastOK);
        lastOK = endMs;
        bucket.successTimes.push(endMs);
      }
      if (--bucket.pending === 0) {
        const startMs = wallStart + second * 1000;
        log({ type: 'bucket', startMs, fresh: bucket.fresh, retained: bucket.retained,
          successOffsetsUs: bucket.successTimes.map((at) => Math.round((at - startMs) * 1000)),
          maxDispatchLagMs: bucket.maxDispatchLagMs });
        buckets.delete(second);
      }
      if (++finished === rate * duration) resolveDone();
    }

    if (lag > 25) {
      stage = 'scheduler';
      finish('MISSED_SLOT');
      return;
    }
    if (useLane) useLane.busy = true;
    req = http.request({ hostname: address, port: 8080, path: '/webhook', method: 'POST',
      agent: useLane ? useLane.agent : false, headers: {
        Host: host,
        'Content-Type': 'application/json',
        'Content-Length': Buffer.byteLength(body),
        'X-GitHub-Event': 'ping',
        'X-GitHub-Delivery': crypto.randomUUID(),
        'X-Hub-Signature-256': signature,
      } }, (res) => {
      stage = 'response';
      status = res.statusCode;
      res.on('error', (err) => finish(err.code ?? 'RESPONSE_ERROR'));
      res.on('end', () => finish(status === 204 ? null : 'HTTP_STATUS'));
      res.resume();
    });
    req.on('socket', (socket) => {
      if (!socket.connecting) stage = 'response';
      else socket.once('connect', () => { stage = 'response'; });
    });
    req.on('error', (err) => finish(err.code ?? 'REQUEST_ERROR'));
    timer = setTimeout(() => {
      finish('DEADLINE');
      req.destroy();
    }, timeoutMs);
    req.end(body);
  }

  for (let seq = 0; seq < rate * duration; seq++) {
    const offset = seq * 1000 / rate;
    const wait = monoStart + offset - performance.now();
    if (wait > 0) await delay(Math.ceil(wait));
    dispatch(seq, wallStart + offset);
  }
  await done;
  await delay(Math.max(0, monoStart + duration * 1000 - performance.now()));
  for (const { agent } of lanes) agent.destroy();
  const endMs = Math.max(latestEnd, wallStart + duration * 1000);
  log({ type: 'summary', startMs: wallStart, endMs, fresh: totals.fresh, retained: totals.retained,
    maxSuccessGapMs: Math.max(maxGapMs, endMs - lastOK) });
}

main().catch((err) => {
  log({ type: 'fatal', error: err.code ?? 'CLIENT_ERROR' });
  process.exitCode = 1;
});
