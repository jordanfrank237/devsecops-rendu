<div class="cover">
  <div class="title">TP 1 — Bandit sur une API Flask vulnérable (SAST)</div>
  <div class="subtitle">DevSecOps — Analyse statique Python : détecter des patterns dangereux</div>
  <div class="meta">
    <strong>Auteur :</strong> TSAKEM Frank<br/>
    <strong>Date :</strong> 2026-04-14<br/>
    <strong>Livrable :</strong> Rapport + preuves (extraits de sorties)
  </div>
</div>

## 1. Objectif

- Exécuter un outil SAST (Bandit) sur du code Python.
- Identifier des patterns vulnérables typiques dans une API web.

Pourquoi : Bandit permet de détecter très tôt (Shift-Left) des risques évidents (exécution de commande, désérialisation, debug mode, crypto faible), avant même de déployer l’application.

## 2. Application auditée

- Projet : `work/tp1-bandit-flask`
- Fichier : `app.py`
- Contrainte : application volontairement vulnérable (objectif pédagogique : générer des alertes Bandit)

## 3. Étapes (avec explications)

### Étape 1 — Installer Bandit et exécuter le scan

Commandes (exemple) :

```bash
python -m pip install bandit
python -m bandit -r . -f txt -o 01_bandit_report.txt
python -m bandit -r . -f json -o 01_bandit_report.json
```

Preuves :

- `preuves/bandit/01_bandit_report.txt`
- `preuves/bandit/01_bandit_report.json`

### Étape 2 — Lire et interpréter les findings

Extraits importants du rapport (preuve) :

```text
B602: subprocess call with shell=True identified, security issue. (High)
Location: .\\app.py:18

B301: pickle.loads(...) can be unsafe when used to deserialize untrusted data. (Medium)
Location: .\\app.py:25

B201: Flask app run with debug=True (High)
Location: .\\app.py:51
```

## 4. Pourquoi ces alertes sont graves (pédagogie)

- **`shell=True`** : si l’attaquant contrôle une partie de la commande, il peut exécuter des commandes arbitraires (CWE-78).
- **`pickle.loads`** : désérialiser une entrée non fiable peut mener à une exécution de code (CWE-502).
- **`debug=True`** : le debugger Flask/Werkzeug peut ouvrir une porte à l’exécution de code si exposé.
- **MD5** : hash faible, déconseillé pour un usage sécurité.

## 5. Recommandations (projet réel)

- Remplacer `subprocess shell=True` par des appels sans shell, avec liste d’arguments, et validation stricte.
- Remplacer `pickle` par JSON (ou un format sûr).
- Désactiver `debug=True` en dehors du poste de dev.
- Utiliser des primitives cryptographiques adaptées (SHA-256, bcrypt/argon2 pour mots de passe).

## 6. Annexes (fichiers / preuves)

- Code : `work/tp1-bandit-flask/app.py`
- Preuves : `preuves/bandit/`
