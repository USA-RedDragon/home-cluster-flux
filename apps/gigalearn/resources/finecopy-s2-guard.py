"""Fail closed. Sample total device memory through startup, unfreeze and every league snapshot."""

import ctypes as c
import json
import os
import re
import signal
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path.cwd()
K = Path("/opt/gigalearn")
LIMIT = 7_200_000_000
RUN = ROOT / "f10-finecopy-s2"
INPUTS = Path("/work/pilot196b/finecopy-s2-inputs")
COPY = INPUTS / "copy-E100"
AIM = "aim://aim.aim.svc.cluster.local:53800"
HASH = None


def launch_args(path):
    cmd = json.loads(path.read_bytes())
    if cmd[:2] != [str(K / "bin/GigaLearnBot"), "train"]:
        raise ValueError("unexpected command")
    required = {
        "--seed": "2",
        "--mini-batch": "500",
        "--run-name": RUN.name,
        "--init-policy": str(COPY),
        "--guide-policy": str(COPY),
        "--run-group": "base11",
        "--aim-repo": AIM,
        "--action-mask": "fine",
        "--save-every": "25000000",
        "--timesteps": "1000000000",
    }
    for flag, value in required.items():
        if cmd.count(flag) != 1 or cmd[cmd.index(flag) + 1] != value:
            raise ValueError(flag)
    return cmd


def latest(folder):
    step = max(
        (int(p.name) for p in folder.iterdir() if p.name.isdecimal() and p.is_dir()),
        default=0,
    )
    if not 0 < step < 1_001_000_000:
        raise RuntimeError(f"unexpected latest checkpoint {step}")
    d = folder / str(step)
    manifest = json.loads((d / "CHECKPOINT.json").read_text())
    stats = json.loads((d / "RUNNING_STATS.json").read_text())
    identity, name = HASH, RUN.name
    if (
        not identity
        or stats["aim_run_hash"] != identity
        or stats["aim_run_name"] != name
        or stats["metrics_run_name"] != name
    ):
        raise RuntimeError("wrong run")
    if stats["total_timesteps"] != step or manifest["RUNNING_STATS.json"] != {
        key: stats[key] for key in ("total_iterations", "total_timesteps")
    }:
        raise RuntimeError("inconsistent checkpoint stats")
    required = {
        model + suffix
        for model in ("POLICY", "CRITIC", "SHARED_HEAD")
        for suffix in (".lt", "_OPTIM.lt")
    }
    required.update(
        (
            "LEAGUE.json",
            "ACTION_MASK.json",
            "CRITIC_SUPPORT.json",
            "ema/POLICY.lt",
            "ema/SHARED_HEAD.lt",
        )
    )
    if json.loads((d / "ACTION_MASK.json").read_bytes()) != {
        "name": "fine",
        "version": 3,
    }:
        raise RuntimeError("wrong action mask")
    if not required.issubset(manifest) or not manifest.get("RNG_STATE.json"):
        raise RuntimeError("incomplete checkpoint manifest")
    for name, size in manifest.items():
        if name == "RUNNING_STATS.json":
            continue
        p = d / name
        if (
            Path(name).is_absolute()
            or ".." in Path(name).parts
            or type(size) is not int
            or not p.is_file()
            or p.stat().st_size != size
        ):
            raise RuntimeError("invalid checkpoint entry: " + name)
        if name.endswith(".lt"):
            with p.open("rb") as f:
                f.seek(-22, os.SEEK_END)
                if f.read(4) != b"PK\x05\x06":
                    raise RuntimeError("invalid archive end: " + name)
    return step


class Memory(c.Structure):
    _fields_ = [(n, c.c_uint64) for n in ("total", "free", "used")]


def ok(code):
    if code:
        raise RuntimeError("NVML/runtime call failed: " + str(code))


def monitor():
    lib = c.CDLL("libnvidia-ml.so.1")
    ok(lib.nvmlInit_v2())
    count = c.c_uint()
    ok(lib.nvmlDeviceGetCount_v2(c.byref(count)))
    if count.value != 1:
        raise RuntimeError("expected exactly one visible GPU")
    dev = c.c_void_p()
    ok(lib.nvmlDeviceGetHandleByIndex_v2(0, c.byref(dev)))
    name = c.create_string_buffer(128)
    ok(lib.nvmlDeviceGetName(dev, name, len(name)))
    if name.value != b"NVIDIA GeForce RTX 2070":
        raise RuntimeError(name.value)
    rt = c.CDLL(str(K / "lib/libcudart.so.13"))
    version = c.c_int()
    ok(rt.cudaRuntimeGetVersion(c.byref(version)))
    if version.value != 13000:
        raise RuntimeError("expected CUDA runtime 13.0")

    def sample():
        m = Memory()
        ok(lib.nvmlDeviceGetMemoryInfo(dev, c.byref(m)))
        if not 0 < m.total or not 0 <= m.used <= m.total or not 0 <= m.free <= m.total:
            raise RuntimeError("invalid memory reading")
        return m.used

    return sample


class Check:
    bad = re.compile(
        r"cuda(?: runtime)? error|cuda.*(?:failed|unsupported|unavailable|out of memory)|no kernel image|invalid device function|driver version is insufficient|CUBLAS_STATUS_|CUDNN_STATUS_|out of memory|nonfinite batch|Aim: .*?(?:dropped|failed|cannot|can.t |unable|ended \(exit|didn.t|never reached)|AimSink:|falling back|self-check failed",
        re.I,
    )

    def __init__(self):
        self.complete = False
        self.peak = 0
        self.aim = False
        self.gpu = False
        self.fused = False
        self.it = 0
        self.fresh = self.guide = self.initialized = False
        self.t0 = time.monotonic()

    def sample(self, value):
        self.peak = max(self.peak, value)
        if self.peak >= LIMIT:
            raise RuntimeError(f"VRAM peak {self.peak} reached limit {LIMIT} bytes")
        if not self.it and time.monotonic() - self.t0 > 1800:
            raise RuntimeError("first iteration timed out")

    def line(self, s):
        global HASH
        if self.bad.search(s):
            raise RuntimeError("trainer error; inspect private trainer log")
        if any(
            x in s
            for x in (
                "Loading checkpoint ",
                "Skipping incomplete checkpoint",
                "Aim: continuing run",
            )
        ):
            raise RuntimeError("unexpected resume")
        if "No checkpoints found, starting new model." in s:
            self.fresh = True
        if f'Guiding policy enabled, loading from "{COPY}"' in s:
            self.guide = True
        if f'Starting the policy from "{COPY}" (the critic starts fresh)' in s:
            self.initialized = True
        suffix = f" ({RUN.name}, experiment base11) on {AIM}"
        if "Aim: a new run" in s and not s.strip().endswith("Aim: a new run" + suffix):
            raise RuntimeError("unexpected new Aim run")
        if "Aim: started run" in s:
            match = re.search(
                r"Aim: started run ([0-9a-f]{24})" + re.escape(suffix) + r"$", s.strip()
            )
            if HASH or not match:
                raise RuntimeError("invalid new Aim identity")
            HASH = match[1]
            self.aim = True
            print("Verified fresh Aim run", HASH, RUN.name, flush=True)
        if "Using GPU device (CUDA" in s and "RTX 2070" in s:
            self.gpu = True
        if "Attention encoders run the fused attention core on CUDA (self-check:" in s:
            self.fused = True
        if "Reached timestep limit of 1000000000, stopping training." in s:
            self.complete = True
        if s.startswith("Total Iterations:"):
            self.it = int(s.split(":")[1].strip().replace(",", ""))
            if not (self.fresh and self.guide and self.initialized):
                raise RuntimeError("expected fresh E100 policy and guide")
            if not (self.aim and self.gpu and self.fused):
                raise RuntimeError("missing Aim, CUDA or fused attention confirmation")
            print("iteration", self.it, "sampled peak bytes", self.peak, flush=True)


def run(cmd, env, sample, root):
    check = Check()
    check.sample(sample())
    proc = None
    with (
        (root / "train.log").open("xb", buffering=0) as log,
        (root / "train.log").open("rb", buffering=0) as stream,
    ):
        try:
            proc = subprocess.Popen(
                cmd,
                stdin=subprocess.DEVNULL,
                stdout=log,
                stderr=subprocess.STDOUT,
                cwd=root,
                env=env,
                start_new_session=True,
            )
            pending = b""
            while True:
                done = proc.poll() is not None
                check.sample(sample())
                chunk = stream.read(65536)
                lines = (pending + chunk).split(b"\n")
                pending = lines.pop()
                for line in lines:
                    text = line.decode(errors="replace")
                    check.line(text)
                if done and not chunk:
                    break
                if not chunk:
                    time.sleep(0.05)
            if pending:
                check.line(pending.decode(errors="replace"))
            if proc.returncode != 0 or check.it < 3 or not check.complete:
                raise RuntimeError(
                    f"early or failed exit {proc.returncode}, iterations={check.it}"
                )
            if latest(root / "checkpoints") < 1_000_000_000:
                raise RuntimeError("missing terminal checkpoint")
        finally:
            if proc is not None and proc.poll() is None:
                signal.signal(signal.SIGTERM, signal.SIG_IGN)
                print("Requesting checkpoint via SIGTERM", flush=True)
                proc.terminate()
                try:
                    proc.wait(timeout=150)
                except subprocess.TimeoutExpired:
                    print("Checkpoint timed out after 150s", flush=True)
                    try:
                        os.killpg(proc.pid, signal.SIGKILL)
                    except ProcessLookupError:
                        pass
                    proc.wait()
                saved = latest(root / "checkpoints")
                print(
                    "Latest verified checkpoint",
                    saved,
                    "advanced",
                    saved > 0,
                    "return code",
                    proc.returncode,
                    flush=True,
                )
            print(
                "last iteration", check.it, "sampled peak bytes", check.peak, flush=True
            )


def main():
    os.umask(0o077)
    cmd = launch_args(INPUTS / "argv.json")
    sample = monitor()
    RUN.mkdir()
    (RUN / "scratch").mkdir()
    (RUN / "collision_meshes").symlink_to(
        K / "collision_meshes", target_is_directory=True
    )
    if not (RUN / "collision_meshes").is_dir():
        raise RuntimeError("missing collision meshes")
    env = dict(
        os.environ,
        HOME=str(RUN),
        TMPDIR=str(RUN),
        PYTHONHOME=str(K),
        GGL_AIM_DIR=str(K / "aim"),
        CUDA_DISABLE_PTX_JIT="1",
        WANDB_MODE="disabled",
        PYTHONDONTWRITEBYTECODE="1",
        AIM_TELEMETRY_ENABLED="0",
        OMP_WAIT_POLICY="passive",
        PYTORCH_CUDA_ALLOC_CONF="expandable_segments:True",
    )
    signal.signal(signal.SIGTERM, lambda *_: sys.exit(143))
    run(cmd, env, sample, RUN)
    # The checkpoint reader needs a running pod to fetch the terminal EMA.
    print("Final checkpoint verified; allowing 300s for pickup", flush=True)
    time.sleep(300)


if __name__ == "__main__":
    main()
