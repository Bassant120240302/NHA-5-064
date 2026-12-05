"""Client for the radiology worker that runs in its own virtual environment (venv_rad)."""
import json
import subprocess
import sys
import threading
from pathlib import Path

from .config import RADIOLOGY_VENV, RADIOLOGY_WORKER

WORKER_SCRIPT = RADIOLOGY_WORKER if RADIOLOGY_WORKER.exists() else Path(__file__).with_name("radiology_worker.py")


def rad_python():
    win = RADIOLOGY_VENV / "Scripts" / "python.exe"
    nix = RADIOLOGY_VENV / "bin" / "python"
    if win.exists():
        return win
    if nix.exists():
        return nix

    tmp_py = Path("/tmp/venv_rad/bin/python")
    if tmp_py.exists():
        return tmp_py

    if WORKER_SCRIPT.exists():
        req_file = Path(__file__).resolve().parents[1] / "requirements-radiology.txt"
        subprocess.run([sys.executable, "-m", "venv", "/tmp/venv_rad"], check=True)
        subprocess.run(
            [
                str(tmp_py),
                "-m",
                "pip",
                "install",
                "--extra-index-url",
                "https://pytorch.org",
                "-r",
                str(req_file),
            ],
            check=True,
        )
        return tmp_py
    return None


class RadWorker:
    """Keeps radiology_worker.py alive so models load only once."""

    def __init__(self, python_path):
        self.lock = threading.Lock()
        self.proc = subprocess.Popen(
            [str(python_path), str(WORKER_SCRIPT)],
            stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=None,
            text=True, encoding="utf-8", bufsize=1,
        )
        for line in self.proc.stdout:
            if line.startswith("@@READY@@"):
                return
        raise RuntimeError("Radiology worker stopped while starting. See the terminal.")

    def analyze(self, text):
        with self.lock:
            if self.proc.poll() is not None:
                raise RuntimeError("Radiology worker is not running.")
            self.proc.stdin.write(json.dumps({"text": text}, ensure_ascii=False) + "\n")
            self.proc.stdin.flush()
            for line in self.proc.stdout:
                if line.startswith("@@RESULT@@"):
                    return json.loads(line[len("@@RESULT@@"):])
        raise RuntimeError("Radiology worker stopped unexpectedly.")
