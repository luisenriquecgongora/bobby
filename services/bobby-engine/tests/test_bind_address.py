import os
import subprocess
import sys
from pathlib import Path


def default_host(**extra):
    env = {k: v for k, v in os.environ.items() if k != "HOST"} | extra
    code = "from src.config import settings; print(settings.HOST)"
    root = Path(__file__).resolve().parent.parent
    return subprocess.run([sys.executable, "-c", code], cwd=root, env=env, capture_output=True, text=True, check=True).stdout.strip()


def test_listens_on_this_computer_only_by_default():
    assert default_host() == "127.0.0.1"
    assert default_host(HOST="0.0.0.0") == "0.0.0.0"
