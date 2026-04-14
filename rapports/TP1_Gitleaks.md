<div class="cover">
  <div class="title">TP 1 — Détection de secrets avec Gitleaks</div>
  <div class="subtitle">DevSecOps — CI/CD (Shift-Left : bloquer les secrets avant qu’ils n’entrent dans Git)</div>
  <div class="meta">
    <strong>Auteur :</strong> TSAKEM Frank<br/>
    <strong>Date :</strong> 2026-04-14<br/>
    <strong>Livrable :</strong> Rapport + preuves (extraits de sorties)
  </div>
</div>

## 1. Objectif

L’objectif de ce TP est de :

- **détecter** des secrets (clés d’API, tokens, mots de passe) dans un dépôt Git ;
- **empêcher** l’introduction de nouveaux secrets via un **hook pre-commit**.

Pourquoi : un secret commité devient très difficile à supprimer proprement (forks, clones, CI logs). Il faut donc **bloquer le problème à la source**.

## 2. Environnement et périmètre

- OS : Windows
- Outil : Gitleaks (binaire Windows)
- Dépôt de démonstration : `work/tp1-gitleaks`

## 3. Étapes (avec explications)

### Étape 1 — Créer un dépôt de test + fichier contenant un “faux secret”

But : simuler une erreur classique (une clé insérée dans un fichier de configuration).

Commande (exemple) :

```bash
git init
echo 'AWS_ACCESS_KEY_ID="AKIA...EXAMPLE"' > config.py
git add config.py
git commit -m "ajout access key id + secret"
```

### Étape 2 — Scanner l’historique Git et produire un rapport JSON

But : prouver que l’outil est capable de retrouver un secret **même s’il est déjà commité**.

Commande (exemple) :

```bash
gitleaks detect --source . --log-opts "HEAD" --report-format json --report-path gitleaks-report.json
```

Extrait du rapport JSON produit (preuve) :

```json
{
  "File": "config.py",
  "RuleID": "aws-access-token",
  "Secret": "AKIAIOSFODNN7EXAMPLE",
  "Author": "TSAKEM Frank"
}
```

Preuves complètes :

- `preuves/gitleaks/gitleaks-report.json`
- `preuves/gitleaks/05_detect_head_after_commit.txt`

### Étape 3 — Mettre en place le hook `pre-commit` pour bloquer les commits

But : passer en mode **prévention** (Shift-Left). Le secret est stoppé **avant** d’entrer dans l’historique.

Commande (exemple) :

```bash
python -m pip install pre-commit
python -m pre_commit install
git commit -m "test hook gitleaks"
```

Extrait de sortie montrant le blocage (preuve) :

```text
Detect hardcoded secrets... Failed
- hook id: gitleaks
- exit code: 1
RuleID: aws-access-token
File: config2.py
Line: 1
leaks found: 1
```

Preuves complètes :

- `preuves/gitleaks/07_commit_blocked_by_hook.txt`
- `work/tp1-gitleaks/.pre-commit-config.yaml`

## 4. Résultats et interprétation

- Un secret “AWS-like” est bien détecté via la règle native `aws-access-token`.
- Le hook bloque le commit : c’est exactement le comportement attendu en DevSecOps (gate).

## 5. Bonnes pratiques (ce qu’on ferait en projet réel)

- Ne jamais commiter de secrets : utiliser `.env` + gestionnaire de secrets (Vault, GitHub Secrets, etc.).
- Ajouter un scan Gitleaks en **CI** sur PR + push.
- Mettre en place une procédure de rotation si un secret a fuité.

## 6. Annexes (fichiers / preuves)

- Dépôt de TP : `work/tp1-gitleaks`
- Preuves : `preuves/gitleaks/`
