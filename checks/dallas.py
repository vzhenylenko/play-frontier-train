"""Replay the reviewed Dallas programs from the published HTML on x86-64 Linux."""

import base64
import hashlib
import json
from pathlib import Path
import platform
import subprocess
import tempfile


# Never run a new binary without first reviewing its digest.
PROGRAMS = {
    "strict": (254, "77fc5106893195b21f829204abc2ad0bd539ce1a45011722d268eec8257b4580"),
    "exact": (255, "35973ab9d80617a1642e610b08dfe1d4b7d455eeb5ab9d5bf35e0fa22d625c5c"),
    "equivalent": (255, "aebbcded9c1a4053813fdacdfe0044b34ca60edbcd5b3cee5fde06b9bd2cb38a"),
}


def digest(data):
    return hashlib.sha256(data).hexdigest()


def require(ok, message):
    if not ok:
        raise ValueError(message)


def read_programs(html):
    assets, _ = json.JSONDecoder().raw_decode(html.split("const embedded = ", 1)[1])

    def asset(name):
        return base64.b64decode(assets[name], validate=True)

    manifest = asset("lesson.json")
    require(f'name="lesson-sha256" content="{digest(manifest)}"' in html, "Lesson digest")
    lesson = json.loads(manifest)
    require(lesson["id"] == "06" and lesson["incomplete"] == [], "Missing Dallas builds")
    variants = {v["id"]: v for v in lesson["variants"]}
    require(set(variants) == set(PROGRAMS) | {"wide"}, "Unexpected set of variants")
    require({k for k in assets if k.endswith(".elf")} ==
            {f"builds/{k}/program.elf" for k in PROGRAMS}, "Unexpected set of executables")

    programs = {}
    for name, variant in variants.items():
        prefix = f"builds/{name}/"
        receipt = asset(prefix + "report.json")
        require(digest(receipt) == variant["reportSha256"], f"{name} report digest")
        report = json.loads(receipt)
        require(report["variantId"] == name, f"{name} report ID")
        require(digest(asset(prefix + "build.log")) == report["logSha256"], f"{name} log")
        if name == "wide":
            require(report["verdict"] == "rejected" and report["artifactSha256"] is None
                    and "overflow_add-result" in report["diagnostic"], "Expected overflow")
            continue

        binary = asset(prefix + "program.elf")
        limit, pin = PROGRAMS[name]
        require(report["verdict"] == "accepted" and
                digest(binary) == pin == report["artifactSha256"], f"{name} unreviewed binary")
        expected = "".join(f"{n + 1 if n < limit else -1}\n" for n in range(256)).encode()
        require(digest(expected) == report["nativeSha256"], f"{name} recorded output")
        programs[name] = binary, expected
    return programs


def main():
    require((platform.system(), platform.machine()) == ("Linux", "x86_64"),
            "Use a native x86-64 Linux host")
    html = Path(__file__).resolve().parents[1] / "docs/index.html"
    programs = read_programs(html.read_text(encoding="utf-8"))
    print("wide rejected for overflow, no executable")
    with tempfile.TemporaryDirectory() as directory:
        for name, (binary, expected) in programs.items():
            path = Path(directory) / name
            path.write_bytes(binary)
            path.chmod(0o700)
            run = subprocess.run([str(path)], cwd=directory, env={}, stdin=subprocess.DEVNULL,
                                 capture_output=True, check=True, timeout=30)
            require(not run.stderr and run.stdout == expected, f"{name} output mismatch")
            print(f"{name} matched the recorded output and independent oracle for all 256 inputs")


if __name__ == "__main__":
    main()
