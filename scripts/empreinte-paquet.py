#!/usr/bin/env python3
"""Empreinte (sha512) et taille d'un paquet dans le fichier des mises à jour.

electron-builder écrit latest.yml avec l'empreinte de l'installateur Windows
qu'il vient de construire ; une fois l'installateur signé par SignPath
(.github/workflows/build.yml), ses octets changent : sans nouvelle empreinte,
electron-updater refuserait le téléchargement (desktop/updater.js).

  empreinte-paquet.py dist/latest.yml dist/<id>-X.Y.Z-win-x64-setup.exe

Remplace les champs sha512 et size de l'entrée du paquet (files: - url:) et le
sha512 de premier niveau (path:). Code de sortie 1 si le paquet n'y figure pas.
Bibliothèque standard uniquement (pas de YAML) : le format est celui, fixe,
d'electron-builder.
"""

import base64
import hashlib
import re
import sys
from pathlib import Path

# indentation, « - » éventuel, clé, valeur
LINE_RE = re.compile(r"^(\s*(?:-\s+)?)(\w+):\s*(.*)$")


def update(manifest, package):
    manifest, package = Path(manifest), Path(package)
    data = package.read_bytes()
    sha512 = base64.b64encode(hashlib.sha512(data).digest()).decode()
    lines = manifest.read_text(encoding="utf-8").splitlines(keepends=True)
    current = None  # paquet décrit par les lignes en cours (url: ou path:)
    found = False
    for i, line in enumerate(lines):
        m = LINE_RE.match(line)
        if not m:
            continue
        prefix, key, value = m.groups()
        if key in ("url", "path"):
            current = value.strip("'\"")
        elif current == package.name and key in ("sha512", "size"):
            lines[i] = f"{prefix}{key}: {sha512 if key == 'sha512' else len(data)}\n"
            found = True
        elif not prefix:
            current = None  # autre clé de premier niveau (files:, releaseDate:…)
    if not found:
        raise ValueError(f"{package.name} absent de {manifest}")
    manifest.write_text("".join(lines), encoding="utf-8")


def main(argv):
    if len(argv) != 2:
        sys.exit(__doc__)
    try:
        update(*argv)
    except (OSError, ValueError) as err:
        print(err, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
