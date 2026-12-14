"""Install the small standalone skill. Never replace a user's existing copy."""
import argparse
from pathlib import Path
import shutil
import sys

ROOT=Path(__file__).resolve().parent
NAME="cityarc-film"

def install(target):
    dest=target.expanduser().resolve()/NAME
    src=ROOT/NAME
    if dest.exists() or dest.is_symlink() or dest.is_relative_to(src):
        raise FileExistsError(f"Choose another skills directory or move the existing installation first: {dest}")
    shutil.copytree(src,dest,ignore=shutil.ignore_patterns("__pycache__","*.pyc",".venv",".cityarc"))
    shutil.copy2(ROOT/"LICENSE",dest/"LICENSE")
    return dest

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("host",choices=("codex","claude"),nargs="?",default="codex")
    p.add_argument("--dest",type=Path,help="Explicit parent directory for the cityarc-film folder")
    args=p.parse_args()
    folder=".agents" if args.host=="codex" else ".claude"
    try:
        print("Installed:",install(args.dest or Path.home()/folder/"skills"))
    except FileExistsError as exc:
        sys.exit(str(exc))
    print("Open a new session. The host agent can prepare a project environment on first use.")
