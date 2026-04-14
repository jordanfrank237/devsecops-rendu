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

- Application web locale (TP) : `work/tp1-bandit-flask`
- URL cible : `http://127.0.0.1:5000`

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
| Medium | 1 |
| Low | 1 |

Alertes principales :

- **Content Security Policy (CSP) Header Not Set** (Medium) : risque accru de XSS / injections côté navigateur si une faille XSS apparaît.
- **Server Leaks Version Information** (Low) : facilite la reconnaissance (fingerprinting) et le ciblage d’exploits.

## 6. Preuves / fichiers générés

- Version ZAP : `preuves/zap/zap_version.txt`
- Log du daemon : `preuves/zap/zap_daemon_out.txt`
- Rapport Markdown : `preuves/zap/baseline_report.md`
- Rapport HTML : `preuves/zap/baseline_report.html`
- Export JSON : `preuves/zap/alerts.json`

## 7. Remarque DVWA (conformité au sujet)

Le TP des supports mentionne DVWA. La même méthode s’applique :

- lancer DVWA (souvent via Docker) ;
- remplacer la variable `TARGET_URL` par l’URL DVWA ;
- relancer le scan pour générer les mêmes livrables.

Une fois DVWA disponible sur ton poste, je fais le run final sur DVWA et j’intègre les preuves dans ce rapport.
