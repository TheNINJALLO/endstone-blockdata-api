from __future__ import annotations

import importlib.util
import json
from pathlib import Path
import struct
import subprocess
import sys
import tempfile
import unittest
import zipfile

ROOT = Path(__file__).resolve().parents[2] if Path(__file__).parent.name == "python" else Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("pending_bds_target", ROOT / "scripts/prepare_bds_target.py")
TARGET = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(TARGET)


class PendingTargetTests(unittest.TestCase):
    def test_verified_archive_and_selected_sdk_cannot_enable_unported_native_hooks(self):
        self.assertEqual(TARGET.DEFAULT_TARGET.name, "bds-1.26.71.json")
        profile = json.loads(TARGET.DEFAULT_TARGET.read_text(encoding="utf-8"))
        # Exercise an explicitly held synthetic target independently of the
        # current release's successful native qualification.
        profile["native_release_ready"] = False
        profile["qualified_platforms"] = []
        profile["status"] = "pending-native-adapter-qualification"
        profile["qualification_required"] = ["Synthetic target has no native qualification"]
        with tempfile.TemporaryDirectory() as directory:
            folder = Path(directory)
            for platform, filename in (("linux-x64", "bedrock_server"), ("windows-x64", "bedrock_server.exe")):
                with self.subTest(platform=platform):
                    header = bytearray(64)
                    if platform == "linux-x64":
                        header[:7] = b"\x7fELF\x02\x01\x01"
                        struct.pack_into("<H", header, 18, 62)
                        struct.pack_into("<HH", header, 54, 56, 0)
                    else:
                        header[:2] = b"MZ"
                        struct.pack_into("<I", header, 60, 64)
                        header.extend(b"PE\0\0\x64\x86" + b"\0" * 18 + b"\x0b\x02")
                    archive = folder / f"{platform}.zip"
                    with zipfile.ZipFile(archive, "w") as zipped:
                        zipped.writestr(filename, header)
                    profile["server_files"][platform] = TARGET.inspect_archive(archive, platform)
                    for version in (None, "0.11.16", "0.11.18", "0.12.0"):
                        report = TARGET.prepare(profile, archive, platform, version)
                        self.assertTrue(report["server_files_verified"])
                        self.assertFalse(report["native_adapter_qualified"])
                        self.assertEqual(report["profile_endstone_version"], "0.11.18")
                        self.assertTrue(report["remaining"])
                    # Listing a platform alone cannot release a pending target.
                    profile["qualified_platforms"] = [platform]
                    self.assertFalse(TARGET.prepare(profile, archive, platform, "0.11.18")["native_adapter_qualified"])
                    target_path = folder / "target.json"
                    target_path.write_text(json.dumps(profile), encoding="utf-8")
                    command = [
                        sys.executable, str(ROOT / "scripts/prepare_bds_target.py"),
                        "--archive", str(archive), "--platform", platform, "--target", str(target_path),
                    ]
                    prepared = subprocess.run(command, capture_output=True, text=True)
                    self.assertEqual(prepared.returncode, 0, prepared.stderr)
                    self.assertEqual(json.loads(prepared.stdout)["selected_endstone_version"], "0.11.18")
                    gated = subprocess.run(command + ["--require-native"], capture_output=True, text=True)
                    self.assertEqual(gated.returncode, 2, gated.stderr)
                    self.assertFalse(json.loads(gated.stdout)["native_adapter_qualified"])


if __name__ == "__main__":
    unittest.main()
