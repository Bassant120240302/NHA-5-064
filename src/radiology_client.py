"""Client for the radiology worker that runs in its own virtual environment (venv_rad)."""
import json
import subprocess
import sys
import threading

from .config import RADIOLOGY_VENV, RADIOLOGY_WORKER


def rad_python():
    win = RADIOLOGY_VENV / "Scripts" / "python.exe"
    nix = RADIOLOGY_VENV / "bin" / "python"
    if win.exists():
        return win
    if nix.exists():
        return nix
    if RADIOLOGY_WORKER.exists():
        subprocess.run([sys.executable, "-m", "venv", str(RADIOLOGY_VENV)], check=True)
        subprocess.run(
            [
                str(nix),
                "-m",
                "pip",
                "install",
                "--extra-index-url",
                "https://pytorch.org",
                "-r",
                "requirements-radiology.txt",
            ],
            check=True,
        )
        return nix
    return None


class RadWorker:
    """Keeps radiology_worker.py alive so models load only once."""

    def __init__(self, python_path):
        self.lock = threading.Lock()
        self.proc = subprocess.Popen(
            [str(python_path), str(RADIOLOGY_WORKER)],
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
