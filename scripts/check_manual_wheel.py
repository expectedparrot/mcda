"""Release smoke test: install a built wheel and build outside the checkout.

Usage: python scripts/check_manual_wheel.py path/to/mcda.whl
Uses installed runtime dependencies via system-site-packages; never downloads.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import venv
from pathlib import Path


def main():
    wheel = Path(sys.argv[1]).resolve()
    root = Path(tempfile.mkdtemp(prefix="mcda-wheel-review-"))
    environment = root / "environment"
    venv.EnvBuilder(with_pip=True, system_site_packages=True).create(environment)
    python = environment / "bin" / "python"
    env = {
        k: v
        for k, v in os.environ.items()
        if k
        not in {
            "PYTHONPATH",
            "OPENAI_API_KEY",
            "EXPECTED_PARROT_API_KEY",
            "ANTHROPIC_API_KEY",
        }
    }
    logs = []

    def run(args):
        completed = subprocess.run(
            [str(python), *args],
            cwd=root,
            env=env,
            text=True,
            capture_output=True,
            timeout=180,
        )
        logs.append(
            {
                "argv": [str(python), *args],
                "cwd": str(root),
                "exit_code": completed.returncode,
                "stdout": completed.stdout,
                "stderr": completed.stderr,
            }
        )
        (root / "smoke-commands.json").write_text(json.dumps(logs, indent=2) + "\n")
        if completed.returncode:
            raise RuntimeError(
                f"Wheel smoke failed; inspect {root}/smoke-commands.json"
            )
        return completed.stdout

    run(
        [
            "-m",
            "pip",
            "install",
            "--no-deps",
            "--no-index",
            "--force-reinstall",
            str(wheel),
        ]
    )
    module = run(["-c", "import mcda; print(mcda.__file__)"]).strip()
    if not Path(module).is_relative_to(environment):
        raise RuntimeError(f"Smoke imported outside installed environment: {module}")
    outputs = {}
    for mode, args in (("sources", ["--sources-only"]), ("executed", [])):
        out = root / mode
        payload = json.loads(
            run(["-m", "mcda.cli", "docs", "manual", "--output-dir", str(out), *args])
        )
        if payload["status"] != "ok":
            raise RuntimeError("Installed CLI did not return a successful envelope.")
        manifest = json.loads((out / "build-manifest.json").read_text())
        if manifest["source_revision"] is not None:
            raise RuntimeError(
                "Installed wheel unexpectedly depends on checkout Git metadata."
            )
        outputs[mode] = payload["data"]
    print(
        json.dumps(
            {
                "passed": True,
                "wheel": str(wheel),
                "module": module,
                "review_directory": str(root),
                "outputs": outputs,
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
