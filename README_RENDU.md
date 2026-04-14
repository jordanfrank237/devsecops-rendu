# Rendu DevSecOps — TSAKEM Frank

Ce dossier contient :

- `work/` : les projets de TP utilisés pour exécuter les outils
- `preuves/` : les sorties brutes (rapports JSON/TXT/HTML/MD) produites pendant les TPs
- `rapports/` : des rapports Markdown prêts à être exportés en PDF
- `index.html` : portail “tout-en-un” (PDF + preuves + code + commandes de démo)

## Export PDF

Deux options courantes :

- **Word** : ouvrir le `.md` dans VS Code (ou un viewer Markdown), copier/coller dans Word, puis `Fichier > Exporter en PDF`.
- **Pandoc** (si installé) : `pandoc rapport.md -o rapport.pdf`.

### Export automatique (recommandé)

Un script d’export est fourni :

- `export_to_pdf.ps1` → génère des PDF dans le dossier `pdf/` à partir des fichiers de `rapports/` et `preuves/zap/`.

Lancer depuis PowerShell :

- `powershell -ExecutionPolicy Bypass -File .\\export_to_pdf.ps1`

Note : le message `Printing pages` affiché par wkhtmltopdf correspond au rendu du PDF, pas à une impression sur imprimante.

## Accès simple (recommandé)

- Ouvrir `index.html` (portail) ou lancer `open_portal.ps1`.

## Remarques importantes

- Les rapports dans `rapports/` sont structurés pour un rendu professionnel (page de garde, étapes, résultats, preuves).
- Les sorties des outils sont conservées telles quelles dans `preuves/` pour traçabilité.
