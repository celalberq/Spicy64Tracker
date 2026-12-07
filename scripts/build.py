from __future__ import annotations
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parents[1]
VERSION = (ROOT / "VERSION").read_text().strip()
NAMES = {"spicy": "Spicy64Tracker"}
RUNTIME = [
    "Resolve-Dependency.ps1",
    "TrackerRuntime.ps1",
    "TrackerRuntime.py",
    "UniversalTrackerBridge.py",
    "SpicyBossLogic.py",
    "NativeSpicySnapshot.py",
]


def run(arguments, **kwargs):
    subprocess.run([str(arg) for arg in arguments], check=True, **kwargs)


def common(app, output):
    (output / "runtime").mkdir(parents=True)
    runtime = RUNTIME
    for name in runtime:
        shutil.copy2(ROOT / "shared/runtime" / name, output / "runtime" / name)
    data_key = "spicy"
    shutil.copytree(ROOT / "data" / data_key, output / "data" / data_key)
    for name in ["LICENSE.txt", "THIRD_PARTY_NOTICES.md"]:
        shutil.copy2(ROOT / name, output / name)
    shutil.copy2(ROOT / "docs" / f"{app}.md", output / "START HERE.md")
    (output / "docs").mkdir()
    for name in ["LICENSING.md", "VALIDATION.md", "DEPENDENCIES.md"]:
        shutil.copy2(ROOT / "docs" / name, output / "docs" / name)
    shutil.copytree(ROOT / "docs/licenses", output / "docs/licenses")
    (output / "version.json").write_text(json.dumps({"app": app, "version": VERSION}, indent=2))


def native(app, output):
    compiler = Path(os.environ["WINDIR"]) / "Microsoft.NET/Framework64/v4.0.30319/csc.exe"
    sources = sorted((ROOT / "apps" / app / "src").glob("*.cs")) + sorted(
        (ROOT / "shared/native").glob("*.cs")
    )
    args = [compiler, "/nologo", "/target:winexe", "/platform:x64"]
    args += [
        "/reference:" + name + ".dll"
        for name in [
            "System.Windows.Forms",
            "System.Drawing",
            "System.Web.Extensions",
            "System.Core",
            "System.Net.Http",
        ]
    ]
    args += [
        f'/win32icon:{ROOT / "data" / app / "app-icon.ico"}',
        f'/out:{output / (NAMES[app]+".exe")}',
        *sources,
    ]
    run(args)


def main():
    parser = argparse.ArgumentParser(
        description="Build independent Windows releases from a clean checkout. No personal files are copied."
    )
    parser.add_argument("--app", choices=["all", *NAMES], default="all")
    args = parser.parse_args()
    (ROOT / "build").mkdir(exist_ok=True)
    (ROOT / "dist").mkdir(exist_ok=True)
    stage = Path(tempfile.mkdtemp(prefix="release-", dir=ROOT / "build"))
    outputs = {}
    for app in NAMES if args.app == "all" else [args.app]:
        output = stage / NAMES[app]
        output.mkdir()
        common(app, output)
        native(app, output)
        archive = ROOT / "dist" / f"{NAMES[app]}-{VERSION}-windows-x64.zip"
        with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED) as package:
            for path in sorted(output.rglob("*")):
                if path.is_file():
                    package.write(path, output.name + "/" + path.relative_to(output).as_posix())
        outputs[app] = str(output)
        print(f"Created {archive}", flush=True)
    (ROOT / "build/latest.json").write_text(json.dumps(outputs, indent=2))
    checksums = []
    for archive in sorted((ROOT / "dist").glob("*.zip")):
        checksums.append(hashlib.sha256(archive.read_bytes()).hexdigest() + "  " + archive.name)
    (ROOT / "dist/SHA256SUMS.txt").write_text("\n".join(checksums) + "\n")


if __name__ == "__main__":
    main()
