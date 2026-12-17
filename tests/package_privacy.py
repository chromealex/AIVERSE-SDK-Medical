"""Run with python3 -B tests/package_privacy.py from the SDK root."""
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools/medical-sdk"))
import package as sdk


class PortableArchive(unittest.TestCase):
    def test_roots(self):
        for sep, root in [("/", "Volumes"), ("/", "Users"), ("/", "home"),
                          ("/", "private/var/folders"), (chr(92), "Users")]:
            for codec in ("utf-8", "utf-16-le", "utf-16-be"):
                path = sep.join(("", root, "fixture", "sample.c"))
                with self.assertRaisesRegex(ValueError, "Local path"):
                    sdk.check_portable(b"binary" + path.encode(codec), "module")
        sdk.check_portable(b"./third_party/example.c", "module")

    @patch.object(sdk.platform, "system", return_value="Darwin")
    def test_module_architecture(self, _system):
        with tempfile.TemporaryDirectory() as tmp:
            module = Path(tmp) / "medical.module"
            for cpu, arch in (("0c000001", "arm64"), ("07000001", "x86_64")):
                module.write_bytes(bytes.fromhex("cffaedfe" + cpu))
                self.assertEqual(sdk.module_target(module), "darwin-" + arch)
            module.write_bytes(b"invalid")
            with self.assertRaises(ValueError):
                sdk.module_target(module)

    def test_installer_is_portable(self):
        sdk.check_portable(Path(sdk.__file__).read_bytes(), "package.py")


if __name__ == "__main__":
    unittest.main()
