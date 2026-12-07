# Alesis Strike MultiPad - Kit Manager

[English](README.md) · **Français**

Outils pour créer et modifier sur ordinateur les « user kits » de l'Alesis
Strike MultiPad, à partir de ses sauvegardes USB :

- `.bkf` : *Save All User Kits* (`Strike/All User Kit And Sample Backup/`) : kits et samples utilisateur ;
- `.fac` : `Strike/BackUp/…/STRIKE_BACKUP_KIT.fac` : kits seulement.

Le format n'est pas documenté par Alesis : il a été rétro-ingénié. **Garder une
copie de la sauvegarde d'origine** avant de charger un fichier produit par ces outils.

![Éditeur web : liste des kits, grille des 9 pads et réglages du pad choisi](docs/images/fr/overview.png)

## Téléchargement

L'application de bureau est disponible dans la [dernière release](https://github.com/Mektoub/alesis-multipad-kit-manager/releases/latest) :

| Système | Paquet |
|---|---|
| Windows (x64) | installateur `…-win-x64-setup.exe`, ou archive `…-win-x64.zip` |
| macOS (Apple Silicon) | `…-mac-arm64.dmg` |
| Linux (Debian, Ubuntu, x64) | `…_amd64.deb` |

Paquets Windows : signature du code gratuite fournie par SignPath.io, certificat
délivré par SignPath Foundation (candidature en cours, voir
[Code signing policy](#code-signing-policy)). Installation et premier lancement :
[Application de bureau](docs/fr/desktop-app.md).

## Commandes

| Commande | Rôle |
|---|---|
| `python3 -m strike_kits export SAUVEGARDE DOSSIER [--no-wav]` | exporte les kits en JSON et les samples utilisateur en WAV |
| `python3 -m strike_kits import SAUVEGARDE DOSSIER -o NOUVELLE` | applique les JSON et les nouveaux WAV, écrit une nouvelle sauvegarde |
| `./dev.sh serve SAUVEGARDE` | lance l'éditeur dans le navigateur sur cette sauvegarde (lancement rapide) |
| `./dev.sh start [--frozen] [SAUVEGARDE]` | lance l'application de bureau (Electron), en développement |
| `./dev.sh package` | construit le paquet .deb de l'application de bureau (`sudo apt install ./desktop/dist/alesis-kit-manager_*.deb`) |
| `./dev.sh release X.Y.Z` | nouvelle version : versions mises à jour, commit et tag `vX.Y.Z` (non poussé) |

`strike_kits` n'a besoin que de Python 3. `./dev.sh serve` et `./dev.sh start`
demandent en plus Node.js : au premier lancement, ils créent l'environnement
virtuel `.venv`, installent les dépendances et construisent l'interface ;
ensuite, ils ne refont que ce qui a changé.

## Exemple

```bash
python3 -m strike_kits export Backup001.bkf mes_kits
# modifier mes_kits/kits/032_Empty.json, déposer des WAV dans mes_kits/wav/
python3 -m strike_kits import Backup001.bkf mes_kits -o Backup002.bkf
```

## Documentation

| Guide | Contenu |
|---|---|
| [Modifier un kit](docs/fr/editing-a-kit.md) | de la sauvegarde sur l'appareil au rechargement, en passant par les JSON |
| [Ajouter un sample](docs/fr/adding-a-sample.md) | format requis, dossier `wav/`, règles et limites |
| [Éditeur web](docs/fr/web-editor.md) | installation, lancement, utilisation, API |
| [Application de bureau](docs/fr/desktop-app.md) | lancement, fonctionnement, dépannage |
| [Contenu de l'export](docs/fr/export-contents.md) | `kits/*.json`, `samples.json`, `wav/` |
| [Paramètres](docs/fr/parameters.md) | sens et plage de chaque champ, et méthode pour en identifier d'autres |
| [Limites connues](docs/fr/limitations.md) | ce qui n'est pas encore couvert ou vérifié |
| [Développement](docs/fr/development.md) | organisation du code, tests, sauvegardes de référence |
| [Code signing policy](docs/fr/code-signing.md) | signature des paquets Windows, rôles de l'équipe, confidentialité |

Formats binaires :

- [docs/fr/bkf-format.md](docs/fr/bkf-format.md) : conteneur `.bkf`, samples, listes d'index et format des kits ;
- [docs/fr/fac-format.md](docs/fr/fac-format.md) : conteneur `.fac`.

Historique des versions : [CHANGELOG.md](CHANGELOG.md).

## Code signing policy

Signature du code gratuite fournie par [SignPath.io](https://about.signpath.io/),
certificat délivré par [SignPath Foundation](https://signpath.org/) (candidature
en cours). Rôles de l'équipe, fichiers signés et confidentialité :
[Code signing policy](docs/fr/code-signing.md). Le programme ne transmet aucune
information à d'autres systèmes en réseau, sauf à la demande de l'utilisateur (la
recherche des mises à jour n'a lieu qu'avec son accord).

## Licence

Copyright © 2026 Mektoub.

Ce programme est un logiciel libre : vous pouvez le redistribuer et le modifier
selon les termes de la licence publique générale GNU (GPL) publiée par la Free
Software Foundation, en version 3 ou (à votre choix) toute version ultérieure.
Il est distribué SANS AUCUNE GARANTIE ; voir [LICENSE](LICENSE) (texte officiel,
en anglais).

Ce projet n'est ni affilié à Alesis ou inMusic, ni approuvé ou soutenu par eux.
*Alesis* et *Strike* sont des marques de leurs propriétaires respectifs. La
sauvegarde des tests (`tests/ressources/Backup001.bkf`) ne contient que des sons
synthétiques ; les samples d'usine y sont référencés par numéro, leur audio reste
dans l'appareil.
