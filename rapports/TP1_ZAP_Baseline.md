<div class="cover">
  <div class="title">TP 1 — ZAP Baseline (DAST)</div>
  <div class="subtitle">DevSecOps — Analyse dynamique : scanner une application en exécution</div>
  <div class="meta">
    <strong>Auteur :</strong> TSAKEM Frank<br/>
    <strong>Date :</strong> 2026-04-14<br/>
    <strong>Livrable :</strong> Rapport + exports (HTML/MD/JSON)
  </div>
</div>

## 1. Objectif

- Exécuter un scan **DAST** automatisé (ZAP baseline) sur une application web en cours d’exécution.
- Produire un rapport lisible (HTML/MD) + un export JSON des alertes.

Pourquoi : le DAST permet d’observer des problèmes visibles “de l’extérieur” (headers, configuration, endpoints exposés), même si le code n’est pas accessible.

## 2. Cible testée

- Application : DVWA (Damn Vulnerable Web Application) via Docker
- URL cible : `http://127.0.0.1:8080`

## 3. Outils

- Java 17 (ZIP) : `tools/jdk17/`
- OWASP ZAP 2.17.0 (Core) : `tools/zap/`
- Script d’exécution local : `work/tp1-zap-baseline/run_zap_baseline_local.py`

## 4. Étapes (avec explications)

### Étape 1 — Démarrer l’application cible

But : le DAST a besoin d’une application **vivante** à scanner.

```bash
pip install -r requirements.txt
python app.py
```

### Étape 2 — Lancer ZAP Baseline (daemon + spider + passif)

But :

- démarrer ZAP en mode “daemon” ;
- crawler (spider) l’app pour découvrir les URLs ;
- exécuter le scan passif et générer les rapports.

Les rapports sont ensuite exportés :

- HTML (lisible pour présentation)
- Markdown (lisible et versionnable)
- JSON (exploitable en CI)

## 5. Résultats (extraits)

Synthèse du rapport ZAP (preuve : `preuves/zap/baseline_report.md`) :

| Niveau | Nombre |
| --- | ---: |
| High | 0 |
| Medium | 2 |
| Low | 5 |

Alertes principales :

- **CSP Header Not Set** (Medium)
- **Missing Anti-clickjacking Header** (Medium)
- **Cookie No HttpOnly Flag** (Low)
- **Cookie without SameSite Attribute** (Low)
- **X-Content-Type-Options Header Missing** (Low)
- **Server Leaks Version Information** (Low)

Extrait “preuve” (depuis `baseline_report.md`) :

```text
| Medium | 2 |
| Low | 5 |
| Content Security Policy (CSP) Header Not Set | Medium | 1 |
| Missing Anti-clickjacking Header | Medium | 1 |
```

## 6. Preuves / fichiers générés

- Version ZAP : `preuves/zap/zap_version.txt`
- Log du daemon : `preuves/zap/zap_daemon_out.txt`
- Rapport Markdown : `preuves/zap/baseline_report.md`
- Rapport HTML : `preuves/zap/baseline_report.html`
- Export JSON : `preuves/zap/alerts.json`

## 7. Remarque DVWA (conformité au sujet)

DVWA est une application volontairement vulnérable : le scan met en évidence des défauts de configuration et des headers de sécurité manquants. Ces alertes sont utiles pour démontrer une démarche DAST en CI/CD (détection + rapport).
