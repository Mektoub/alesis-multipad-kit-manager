"""Tests du recalcul des empreintes de latest.yml après la signature de
l'installateur Windows (scripts/empreinte-paquet.py)."""

import base64
import hashlib
import importlib.util
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
_spec = importlib.util.spec_from_file_location("empreinte_paquet", ROOT / "scripts" / "empreinte-paquet.py")
ep = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(ep)

SETUP = "alesis-kit-manager-1.0.0-win-x64-setup.exe"
# latest.yml tel qu'electron-builder l'écrit (installateur avant signature)
MANIFEST = f"""version: 1.0.0
files:
  - url: {SETUP}
    sha512: AVANT==
    size: 3
path: {SETUP}
sha512: AVANT==
releaseDate: '2026-12-07T10:00:00.000Z'
"""


class Empreinte(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = Path(tmp.name)
        self.manifest = self.dir / "latest.yml"
        self.manifest.write_text(MANIFEST, encoding="utf-8")

    def package(self, name, content):
        path = self.dir / name
        path.write_bytes(content)
        return path

    def test_empreinte_et_taille_du_paquet_signe(self):
        signed = b"installateur signe"
        ep.update(self.manifest, self.package(SETUP, signed))
        sha512 = base64.b64encode(hashlib.sha512(signed).digest()).decode()
        self.assertEqual(
            self.manifest.read_text(encoding="utf-8"),
            MANIFEST.replace("AVANT==", sha512).replace("size: 3", f"size: {len(signed)}"),
        )

    def test_paquet_absent_du_manifeste(self):
        with self.assertRaisesRegex(ValueError, "autre.exe absent de"):
            ep.update(self.manifest, self.package("autre.exe", b"x"))
        self.assertEqual(self.manifest.read_text(encoding="utf-8"), MANIFEST)

    def test_valeurs_entre_guillemets(self):
        self.manifest.write_text(MANIFEST.replace(f"url: {SETUP}", f"url: '{SETUP}'"), encoding="utf-8")
        ep.update(self.manifest, self.package(SETUP, b"signe"))
        self.assertNotIn("AVANT==", self.manifest.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
