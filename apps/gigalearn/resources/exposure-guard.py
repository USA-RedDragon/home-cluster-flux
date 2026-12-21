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
LIMIT = 8_200_000_000


def launch_args(args):
    import argparse

    global RUN, HASH, AIM, STEP, SOURCE, SOURCE_HASH, FORK
    p_fork = "f10-exposure"
    p = argparse.ArgumentParser(allow_abbrev=False)
    p.add_argument("--checkpoint", type=int, required=True)
    p.add_argument("--aim-run", required=True)
    p.add_argument("--gae-lambda", required=True)
    p.add_argument("--no-obs-ball-pred-reuse", action="store_true", required=True)
    p.add_argument("--external-mix", required=True)
    p.add_argument("--fork", choices=[p_fork])
    p.add_argument("--save-every", type=int)
    opt = p.parse_args(args)
    cmd = json.loads((ROOT / "restart/argv.json").read_bytes())
    if cmd[:2] != [str(K / "bin/GigaLearnBot"), "train"] or "--external-mix" in cmd:
        raise ValueError("unexpected source command")
    for flag in (
        "--run-name",
        "--aim-repo",
        "--seed",
        "--gae-lambda",
        "--obs-ball-pred",
        "--obs-ball-pred-reuse",
    ):
        if cmd.count(flag) != 1:
            raise ValueError(flag)
    if cmd[cmd.index("--seed") + 1] != "2":
        raise ValueError("wrong seed")
    RUN = ROOT / cmd[cmd.index("--run-name") + 1]
    HASH = opt.aim_run
    AIM = cmd[cmd.index("--aim-repo") + 1]
    STEP = opt.checkpoint
    SOURCE, SOURCE_HASH, FORK = RUN, HASH, bool(opt.fork)
    if FORK:
        if SOURCE != ROOT / "f10-team-open-pilot196b" or not re.fullmatch(
            "[0-9a-f]{24}", SOURCE_HASH
        ):
            raise ValueError("wrong source")
        if cmd.count("--save-every") != 1 or not opt.save_every or opt.save_every <= 0:
            raise ValueError("save interval")
        RUN, HASH = ROOT / opt.fork, None
        cmd[cmd.index("--run-name") + 1] = RUN.name
        cmd[cmd.index("--save-every") + 1] = str(opt.save_every)
    elif opt.save_every is not None:
        raise ValueError("save interval requires fork")
    cmd.remove("--obs-ball-pred-reuse")
    cmd[cmd.index("--gae-lambda") + 1] = opt.gae_lambda
    cmd.extend(["--external-mix", opt.external_mix])
    return cmd


def prepare_fork():
    import shutil
    import tempfile

    if not FORK:
        raise ValueError("fork not requested")
    src = SOURCE / "checkpoints"
    if SOURCE.is_symlink() or src.is_symlink() or latest(src) != STEP:
        raise RuntimeError("latest checkpoint differs from pin")
    if os.path.lexists(RUN):
        raise FileExistsError(RUN)
    # Never share writable policy history or optimizer files with the parent.
    with tempfile.TemporaryDirectory(dir=ROOT, prefix=".fork-") as tmp:
        stage = Path(tmp) / RUN.name
        cp = stage / "checkpoints"
        cp.mkdir(parents=True)
        (stage / "scratch").mkdir()
        (stage / "collision_meshes").symlink_to(K / "collision_meshes")
        for name in (str(STEP), "policy_versions", "ACTION_MASK.json"):
            item = src / name
            if item.is_symlink() or any(p.is_symlink() for p in item.rglob("*")):
                raise RuntimeError("symlink in source")
            if name == "ACTION_MASK.json":
                shutil.copyfile(item, cp / name)
            else:
                shutil.copytree(item, cp / name)
        if latest(cp) != STEP or latest(src) != STEP:
            raise RuntimeError("changed checkpoint")
        # Exclusive creation also rejects another concurrent fork and empty stale directories.
        RUN.mkdir()
        for item in stage.iterdir():
            item.rename(RUN / item.name)


def latest(folder):
    step = max(
        (int(p.name) for p in folder.iterdir() if p.name.isdecimal() and p.is_dir()),
        default=0,
    )
    if not 216169307 <= step < 2500000000:
        raise RuntimeError(f"unexpected latest checkpoint {step}")
    d = folder / str(step)
    manifest = json.loads((d / "CHECKPOINT.json").read_text())
    stats = json.loads((d / "RUNNING_STATS.json").read_text())
    parent = FORK and (folder == SOURCE / "checkpoints" or step == STEP)
    identity, name = (SOURCE_HASH, SOURCE.name) if parent else (HASH, RUN.name)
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
        for model in ("POLICY", "POLICY_LOG_STD", "CRITIC", "SHARED_HEAD")
        for suffix in (".lt", "_OPTIM.lt")
    }
    if FORK:
        required.update(
            (
                "LEAGUE.json",
                "ACTION_MASK.json",
                "CRITIC_SUPPORT.json",
                "ema/POLICY.lt",
                "ema/POLICY_LOG_STD.lt",
                "ema/SHARED_HEAD.lt",
            )
        )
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
        self.t0 = time.monotonic()

    def sample(self, value):
        self.peak = max(self.peak, value)
        if self.peak > LIMIT:
            raise RuntimeError(f"VRAM peak {self.peak} exceeds {LIMIT} bytes")
        if not self.it and time.monotonic() - self.t0 > 1800:
            raise RuntimeError("first iteration timed out")

    def line(self, s):
        global HASH
        if self.bad.search(s):
            raise RuntimeError("trainer error; inspect private trainer log")
        if any(
            x in s for x in ("No checkpoints found", "Skipping incomplete checkpoint")
        ):
            raise RuntimeError("checkpoint rejected")
        if s.startswith("Loading checkpoint "):
            if f'"checkpoints/{STEP}"' not in s:
                raise RuntimeError("wrong checkpoint")
            self.loaded = True
        suffix = f" ({RUN.name}, experiment Thaw-f10-pilot) on {AIM}"
        if "Aim: a new run" in s:
            if not FORK or HASH or not s.strip().endswith("Aim: a new run" + suffix):
                raise RuntimeError("unexpected new Aim run")
        if "Aim: started run" in s:
            match = re.search(
                r"Aim: started run ([0-9a-f]{24})" + re.escape(suffix) + r"$", s.strip()
            )
            if not FORK or HASH or not match or match[1] == SOURCE_HASH:
                raise RuntimeError("invalid new Aim identity")
            HASH = match[1]
            self.aim = True
            print("Verified fresh Aim run", HASH, RUN.name, flush=True)
        if "Aim: continuing run " in s:
            if not HASH or not s.strip().endswith(
                "Aim: continuing run " + HASH + suffix
            ):
                raise RuntimeError("unexpected Aim continuation")
            self.aim = True
        if "Using GPU device (CUDA" in s and "RTX 2070" in s:
            self.gpu = True
        if "Attention encoders run the fused attention core on CUDA (self-check:" in s:
            self.fused = True
        if "Reached timestep limit of 2500000000, stopping training." in s:
            self.complete = True
        if s.startswith("Total Iterations:"):
            self.it = int(s.split(":")[1].strip().replace(",", ""))
            if FORK and not getattr(self, "loaded", False):
                raise RuntimeError("missing fork checkpoint load")
            if not (self.aim and self.gpu and self.fused):
                raise RuntimeError("missing Aim, CUDA or fused attention confirmation")
            print("iteration", self.it, "sampled peak bytes", self.peak, flush=True)


def run(cmd, env, sample, root):
    check = Check()
    check.sample(sample())
    proc = None
    step = latest(root / "checkpoints")
    if step != STEP:
        raise RuntimeError(f"expected checkpoint {STEP}, found {step}")
    print("Resuming checkpoint", step, flush=True)
    with (
        (root / "train-vram351.log").open("xb", buffering=0) as log,
        (root / "train-vram351.log").open("rb", buffering=0) as stream,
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
                    if (
                        text.startswith("Loading checkpoint ")
                        and f'"checkpoints/{step}"' not in text
                    ):
                        raise RuntimeError(text)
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
                    saved > step,
                    "return code",
                    proc.returncode,
                    flush=True,
                )
            print(
                "last iteration", check.it, "sampled peak bytes", check.peak, flush=True
            )


def main(args):
    os.umask(0o077)
    cmd = launch_args(args)
    if not (SOURCE / "collision_meshes").samefile(K / "collision_meshes"):
        raise RuntimeError("wrong source meshes")
    sample = monitor()
    if FORK:
        prepare_fork()
    if not (RUN / "collision_meshes").samefile(K / "collision_meshes"):
        raise RuntimeError("wrong collision meshes")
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
    if latest(RUN / "checkpoints") != STEP:
        raise RuntimeError("latest checkpoint differs from pin")
    run(cmd, env, sample, RUN)


if __name__ == "__main__":
    main(sys.argv[1:])
