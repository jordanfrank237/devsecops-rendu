# Publier le portail sur GitHub Pages

Objectif : rendre accessible le portail `index.html` + les PDF à n’importe qui via un lien public.

## 1) Préparer (important)

Dans ce dossier, certains éléments ne doivent pas être publiés car trop volumineux / inutiles pour la lecture :

- `tools/` (outils téléchargés)
- `work/**/node_modules/` (dépendances npm)
- `work/**/.zap-data/` (données ZAP très volumineuses)

Un fichier `.gitignore` est déjà présent pour éviter de les pousser.

## 2) Créer le dépôt GitHub

- Sur GitHub : **New repository**
- Nom recommandé : `devsecops-rendu`
- Visibilité : **Public** (recommandé pour GitHub Pages)

## 3) Publier (méthode CLI)

Ouvrir PowerShell dans ce dossier (`Rendu_DevSecOps_TSAKEM_Frank`) puis :

```powershell
git init
git add .
git commit -m "Rendu DevSecOps (portail + PDF)"
git branch -M main
git remote add origin https://github.com/<TON_USER>/<TON_REPO>.git
git push -u origin main
```

## 4) Activer GitHub Pages

Dans le repo GitHub :

- **Settings** → **Pages**
- **Build and deployment** → **Source : Deploy from a branch**
- Branch : `main`
- Folder : `/ (root)`
- Save

## 5) Lien à envoyer au professeur

Après activation, GitHub affiche une URL de type :

`https://<TON_USER>.github.io/<TON_REPO>/`

Le portail :

`https://<TON_USER>.github.io/<TON_REPO>/index.html`

## 6) Vérification rapide

Le professeur doit pouvoir :

- ouvrir le portail,
- cliquer sur les PDF (`pdf/…`),
- cliquer sur les preuves (`preuves/…`) et les lire dans le navigateur.
