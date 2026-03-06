#!/usr/bin/env python3
"""Bootstrap script for local PACT development."""

from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys
from pathlib import Path


BALANCEDGO_REPO = "https://github.com/lnz/BalancedGo.git"
BALANCEDGO_COMMIT = "8eb13b13d648b2b0964175da5a8d4ec0da400165"
BALANCEDGO_BRANCH = "shellio"
NAUTY_VERSION = "2_8_6"
NAUTY_URL = f"https://pallini.di.uniroma1.it/nauty{NAUTY_VERSION}.tar.gz"


def run(cmd: list[str], cwd: Path | None = None) -> None:
    print("+", " ".join(cmd))
    subprocess.run(cmd, cwd=str(cwd) if cwd else None, check=True)


def ensure_commands(commands: list[str]) -> None:
    missing = [c for c in commands if shutil.which(c) is None]
    if missing:
        raise RuntimeError(f"Missing required commands: {', '.join(missing)}")


def ensure_balancedgo(lib_dir: Path) -> None:
    target = lib_dir / "BalancedGo"
    binary = target / "BalancedGo"
    if binary.is_file() and os.access(binary, os.X_OK):
        print(f"BalancedGo already available at {binary}")
        return

    if not target.exists():
        run(["git", "clone", "--branch", BALANCEDGO_BRANCH, BALANCEDGO_REPO, str(target)])

    run(["git", "fetch", "--all", "--tags"], cwd=target)
    run(["git", "checkout", BALANCEDGO_COMMIT], cwd=target)
    run(["go", "build"], cwd=target)


def ensure_nauty(lib_dir: Path) -> None:
    target = lib_dir / "nauty"
    if target.is_dir() and (target / "dreadnaut").exists():
        print(f"nauty already available at {target}")
        return

    archive = lib_dir / "nauty.tgz"
    extracted = lib_dir / f"nauty{NAUTY_VERSION}"

    if not target.is_dir():
        run(["curl", "-L", NAUTY_URL, "--output", str(archive)])
        run(["tar", "-xzf", str(archive), "-C", str(lib_dir)])
        archive.unlink(missing_ok=True)
        if target.exists():
            shutil.rmtree(target)
        extracted.rename(target)

    run(["./configure"], cwd=target)
    run(["make"], cwd=target)


def install_python_deps(python: str) -> None:
    run([python, "-m", "pip", "install", "--upgrade", "pip"])
    run([python, "-m", "pip", "install", "-e", ".[dev]"])


def run_healthcheck(python: str, strict: bool) -> None:
    cmd = [python, "-m", "pact.doctor"]
    if strict:
        cmd.append("--strict")
    run(cmd)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Bootstrap PACT dependencies and validate setup."
    )
    parser.add_argument("--python", default=sys.executable, help="Python interpreter to use.")
    parser.add_argument("--no-install", action="store_true", help="Skip pip install step.")
    parser.add_argument(
        "--no-healthcheck",
        action="store_true",
        help="Skip pact-doctor healthcheck.",
    )
    parser.add_argument(
        "--strict-healthcheck",
        action="store_true",
        help="Run `pact.doctor --strict` as final step.",
    )
    args = parser.parse_args(argv)

    root = Path(__file__).resolve().parent.parent
    lib_dir = root / "lib"
    lib_dir.mkdir(exist_ok=True)

    ensure_commands(["git", "go", "curl", "tar", args.python])
    ensure_balancedgo(lib_dir)
    ensure_nauty(lib_dir)

    if not args.no_install:
        install_python_deps(args.python)

    if not args.no_healthcheck:
        run_healthcheck(args.python, strict=args.strict_healthcheck)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
