# Planning Poker — B1-4

Application web simple de Planning Poker réalisée avec Python et Streamlit.

## Fonctionnalités

- Import et validation d'un backlog JSON.
- Configuration des participants et de la règle (stricte ou médiane).
- Votes individuels masqués jusqu'à la révélation.
- Revote lorsque la règle n'est pas satisfaite.
- Carte café : pause si tous les participants la choisissent ; revote si elle est mélangée à des estimations numériques.
- Sauvegarde et reprise d'une session au format JSON.
- Export des estimations finales au format JSON.

> L'application est une simulation locale : les participants saisissent leurs votes à tour de rôle sur le même navigateur. Elle ne fournit pas encore de synchronisation multi-appareils ni d'authentification.

## Prérequis

- Python 3.10 ou supérieur.
- pip.

## Installation

```bash
python -m venv .venv
# Windows PowerShell
.venv\\Scripts\\Activate.ps1
# macOS / Linux
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Lancer l'application

```bash
streamlit run app.py
```

Streamlit affiche l'adresse locale à ouvrir dans le navigateur.

## Lancer les tests

```bash
python -m pytest -v
```

## Format du backlog

```json
{
  "project": "Mon projet",
  "stories": [
    {
      "id": "US-01",
      "title": "Créer un compte",
      "description": "En tant qu'utilisateur..."
    }
  ]
}
```

Un exemple complet se trouve dans `exemples/backlog.json`.

## Arborescence

- `app.py` : interface Streamlit.
- `src/planning_poker/` : logique métier, backlog, session, sauvegarde et export.
- `tests/` : tests automatisés.
- `exemples/` : fichiers JSON d'exemple.
- `docs/adr/` : décisions d'architecture.
- `rendus/` : rendus des séances R0 à R2.

## Limites connues

- Les votes sont saisis successivement sur un seul navigateur ; le masquage est une convention d'interface et non une garantie de confidentialité entre personnes ayant accès à l'appareil.
- Pas de connexion réseau entre participants, de comptes utilisateurs ou de base de données.
- Les rétrospectives des séances 3 et 4 sont à compléter avec les faits observés par le binôme.
- `AI_LOG.md` doit être complété pour les usages d'IA des séances précédentes à partir de l'historique réel.

## Documentation technique avec Doxygen

La documentation du code source est générée automatiquement avec Doxygen à
partir des commentaires présents dans les modules Python.

### Génération locale

1. Installer [Doxygen](https://www.doxygen.nl/) et, pour les graphes, Graphviz.
2. Depuis la racine du dépôt, exécuter :

```bash
doxygen Doxyfile
```

3. Ouvrir `build/doxygen/html/index.html` dans un navigateur.

### Génération et publication automatiques

Le workflow `.github/workflows/documentation.yml` génère la documentation à
chaque push et lors des pull requests. Lors d'un push sur la branche par défaut,
il la publie également sur GitHub Pages.

Dans les paramètres du dépôt GitHub, vérifier que **Settings > Pages > Build and
deployment > Source** est réglé sur **GitHub Actions**. Le workflow utilise les
permissions `pages: write` et `id-token: write` nécessaires au déploiement.
