# Airtable NéoBâti: export du schéma

Script Python qui exporte automatiquement le schéma (tables, champs, types) de la base Airtable du projet NéoBâti, via l'API Airtable.

## Contenu du dépôt

- `export_schema.py`: script d'export.
- `airtable/schema.json`: schéma complet au format JSON.
- `airtable/schema.md`: schéma lisible, au format Markdown.

## Utilisation

1. Créer un jeton personnel Airtable limité à la base concernée, avec uniquement la portée `schema.bases:read` (lecture du schéma, aucun accès aux données).
2. Installer la dépendance: `pip install requests`
3. Lancer le script: `python export_schema.py`

## Sécurité

Le jeton Airtable n'est jamais enregistré dans ce dépôt. Seul le schéma est exporté, aucune donnée de la base.

## Outils

Python, API Airtable, Git/GitHub.

