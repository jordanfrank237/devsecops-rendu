<div class="cover">
  <div class="title">TP 1 — Générer un SBOM avec Syft</div>
  <div class="subtitle">DevSecOps — Supply Chain : inventaire des composants (SBOM)</div>
  <div class="meta">
    <strong>Auteur :</strong> TSAKEM Frank<br/>
    <strong>Date :</strong> 2026-04-14<br/>
    <strong>Livrable :</strong> Rapport + SBOM CycloneDX
  </div>
</div>

## 1. Objectif

- Générer un **SBOM** (Software Bill of Materials) : liste structurée des composants logiciels.
- Exporter en format standard : **CycloneDX JSON**.

Pourquoi : un SBOM permet de répondre à des questions essentielles en sécurité supply-chain :

- “Quelles dépendances exactes sont dans mon artefact ?”
- “Suis-je impacté si une CVE sort sur une librairie donnée ?”
- “Quelles licences sont utilisées ?”

## 2. Artefact analysé

- Cible : le projet Node.js du TP `work/tp1-npm-audit`
- Mode d’analyse : `dir:` (répertoire, basé sur `package-lock.json`)

## 3. Étapes (avec explications)

### Étape 1 — Générer le SBOM

Commande (exemple) :

```bash
syft "dir:work/tp1-npm-audit" -o cyclonedx-json=sbom-cyclonedx.json
```

Note : Syft a affiché un warning car aucun nom/version explicite n’était fourni pour un dossier. Cela n’empêche pas la génération du SBOM.

Extrait de log (preuve) :

```text
WARN no explicit name and version provided for directory source, deriving artifact ID from the given path
```

Preuves :

- `preuves/syft/01_syft_generate_sbom.txt`
- `preuves/syft/sbom-cyclonedx.json`

### Étape 2 — Vérifier le contenu (exemples)

Dans le SBOM, on retrouve par exemple des packages NPM détectés :

- `jquery`
- `lodash`
- le package du projet lui-même

## 4. Résultats et interprétation

- Le SBOM CycloneDX est généré et exploitable (format standard).
- Il permet d’alimenter ensuite une étape SCA (ex. Grype/Trivy, politiques licences, etc.).

## 5. Annexes (fichiers / preuves)

- SBOM : `preuves/syft/sbom-cyclonedx.json`
- Logs : `preuves/syft/01_syft_generate_sbom.txt`
