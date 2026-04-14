<div class="cover">
  <div class="title">TP 1 — Audit npm et correction (SCA)</div>
  <div class="subtitle">DevSecOps — Analyse des dépendances (Software Composition Analysis)</div>
  <div class="meta">
    <strong>Auteur :</strong> TSAKEM Frank<br/>
    <strong>Date :</strong> 2026-04-14<br/>
    <strong>Livrable :</strong> Rapport + preuves (extraits de sorties)
  </div>
</div>

## 1. Objectif

- Identifier des vulnérabilités dans les dépendances NPM via **`npm audit`**.
- Appliquer une correction automatique via **`npm audit fix`**.
- Vérifier que le projet repasse à **0 vulnérabilité**.

Pourquoi : les dépendances tierces représentent une surface d’attaque importante. Un projet “propre” côté code peut être vulnérable via ses librairies.

## 2. Projet utilisé

- Projet : `work/tp1-npm-audit`
- Dépendances installées volontairement en versions vulnérables :
  - `lodash@4.17.15`
  - `jquery@3.4.0`

## 3. Étapes (avec explications)

### Étape 1 — Initialiser le projet et installer les dépendances

But : obtenir un `package-lock.json` et un graphe de dépendances exploitable par `npm audit`.

```bash
npm init -y
npm install lodash@4.17.15 jquery@3.4.0 --save
```

Preuve : `preuves/npm_audit/01_npm_install.txt`

### Étape 2 — Lancer l’audit initial

But : identifier les vulnérabilités connues (CVE / GHSA) qui touchent les versions installées.

```bash
npm audit --audit-level=low
```

Extrait de la sortie (preuve) :

```text
jquery  <=3.4.1
Severity: moderate
... Potential XSS vulnerability ...

lodash  <=4.17.23
Severity: high
... Command Injection ... Prototype Pollution ...

2 vulnerabilities (1 moderate, 1 high)
To address all issues, run:
  npm audit fix
```

Preuves complètes :

- `preuves/npm_audit/02_npm_audit_before_fix.txt`
- `preuves/npm_audit/02_npm_audit_before_fix.json`

### Étape 3 — Appliquer la correction

But : mettre à jour les dépendances vers des versions corrigées en respectant les règles NPM.

```bash
npm audit fix
```

Preuve : `preuves/npm_audit/03_npm_audit_fix.txt`

### Étape 4 — Vérifier après correction

But : prouver que le correctif a supprimé les alertes.

```bash
npm audit --audit-level=low
```

Extrait (preuve) :

```text
found 0 vulnerabilities
```

Preuves complètes :

- `preuves/npm_audit/04_npm_audit_after_fix.txt`
- `preuves/npm_audit/04_npm_audit_after_fix.json`

## 4. Résultats et interprétation

- Avant correction : vulnérabilités détectées (dont une **High**).
- Après correction : audit clean (**0 vulnérabilité**).

## 5. Bonnes pratiques (projet réel)

- Ajouter un `npm audit` en CI à chaque Pull Request.
- Mettre un seuil bloquant (ex. fail sur High/Critical).
- Coupler avec un outil SCA plus complet (Dependabot, Snyk, etc.) selon le contexte.

## 6. Annexes (fichiers / preuves)

- Projet : `work/tp1-npm-audit`
- Preuves : `preuves/npm_audit/`
