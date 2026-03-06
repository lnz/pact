"""Environment diagnostics for PACT."""

from __future__ import annotations

import argparse
import importlib
import os
import shutil
import sys
from pathlib import Path

import networkx as nx


BALGO_ENV_VAR = "PACT_BALGO_PATH"
DEFAULT_BALGO_PATH = Path("lib/BalancedGo/BalancedGo")
DEFAULT_NAUTY_DIR = Path("lib/nauty")


def _ok(label: str, detail: str) -> tuple[bool, str]:
    return True, f"[OK] {label}: {detail}"


def _err(label: str, detail: str) -> tuple[bool, str]:
    return False, f"[ERR] {label}: {detail}"


def _find_balgo() -> tuple[bool, str]:
    env_path = os.environ.get(BALGO_ENV_VAR)
    candidates = []
    if env_path:
        candidates.append(Path(env_path).expanduser())
    candidates.append(DEFAULT_BALGO_PATH)

    for candidate in candidates:
        if candidate.is_file() and os.access(candidate, os.X_OK):
            return _ok("BalancedGo", f"found executable at {candidate}")

    on_path = shutil.which("BalancedGo")
    if on_path:
        return _ok("BalancedGo", f"found on PATH at {on_path}")

    return _err(
        "BalancedGo",
        "missing binary. Run ./scripts/bootstrap.sh or set PACT_BALGO_PATH.",
    )


def _check_nauty() -> tuple[bool, str]:
    if DEFAULT_NAUTY_DIR.is_dir():
        return _ok("nauty", f"found source/build directory at {DEFAULT_NAUTY_DIR}")
    return _err("nauty", "directory lib/nauty not found. Run ./scripts/bootstrap.sh.")


def _check_imports() -> tuple[bool, str]:
    modules = ["pact", "pact.simple", "pact.graphwrapper", "pact.hombase"]
    missing = []
    for mod in modules:
        try:
            importlib.import_module(mod)
        except Exception as exc:  # pragma: no cover - defensive
            missing.append(f"{mod} ({exc})")

    if missing:
        return _err("imports", "; ".join(missing))
    return _ok("imports", "core modules import cleanly")


def _check_runtime_smoke() -> tuple[bool, str]:
    try:
        from pact.simple import count_homs, setup_pattern_for_homcount

        pattern = nx.path_graph(2)
        host = nx.path_graph(3)
        prepared = setup_pattern_for_homcount(pattern, threads=1, retries=1)
        result = count_homs(prepared, host, per_vertex=False)
        return _ok("runtime", f"simple hom-count ran successfully (result={result})")
    except Exception as exc:
        return _err(
            "runtime",
            f"hom-count smoke test failed ({exc}). Ensure bootstrap completed successfully.",
        )


def run_checks(strict: bool = False) -> int:
    checks = [_check_imports, _find_balgo, _check_nauty]
    if strict:
        checks.append(_check_runtime_smoke)

    print("PACT doctor diagnostics")
    print(f"python={sys.version.split()[0]}")

    all_ok = True
    for check in checks:
        ok, message = check()
        all_ok &= ok
        print(message)

    if all_ok:
        print("All checks passed.")
        return 0

    print("One or more checks failed.")
    return 1


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Validate PACT local installation and native dependencies."
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Include runtime smoke test (requires native deps and full setup).",
    )
    args = parser.parse_args(argv)
    return run_checks(strict=args.strict)


if __name__ == "__main__":
    raise SystemExit(main())
