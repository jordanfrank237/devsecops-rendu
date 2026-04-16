<div class="cover">
  <div class="title">TP 3 — SonarQube local avec Docker (SAST)</div>
  <div class="subtitle">DevSecOps — Qualité + sécurité du code via analyse statique (SonarQube)</div>
  <div class="meta">
    <strong>Auteur :</strong> TSAKEM Frank<br/>
    <strong>Date :</strong> 2026-04-14<br/>
    <strong>Livrable :</strong> Rapport d’expérimentation + preuves (commandes / résultats)
  </div>
</div>

## 1. Objectif

Mettre en place **SonarQube en local** via Docker afin de :

- centraliser l’analyse statique de code (qualité + sécurité),
- détecter des défauts (bugs, code smells, vulnérabilités) sur un projet,
- obtenir des métriques et un tableau de bord (issues, security hotspots, quality gate).

Pourquoi : en DevSecOps, l’analyse SAST sert de **gate** dans la chaîne CI/CD (on bloque si le seuil qualité/sécurité n’est pas respecté).

## 2. Environnement

- OS : Windows + Docker Desktop
- SonarQube : `sonarqube:lts-community`
- Base : PostgreSQL (conteneur)
- Déploiement : `docker compose`

## 3. Déploiement SonarQube (Docker)

### Étape 1 — Lancer les conteneurs

Dans `work/tp3-sonarqube/` :

```bash
docker compose up -d
```

Preuve (sortie terminal) :

- `preuves/sonarqube/01_compose_up.txt`

Ce compose démarre :

- `db` : PostgreSQL (stockage persistant)
- `sonarqube` : serveur SonarQube (port 9000)

Fichiers :

- `work/tp3-sonarqube/docker-compose.yml`

### Étape 2 — Vérifier l’accès

Ouvrir :

- http://127.0.0.1:9000

Login initial (par défaut) :

- utilisateur : `admin`
- mot de passe : `admin`

Remarque : SonarQube peut demander de changer le mot de passe au premier login.

Preuve (service UP) :

- `preuves/sonarqube/03_system_status.json`

## 4. Analyse d’un projet (scan)

### Étape 3 — Choisir un projet à analyser

Pour l’expérimentation, on peut analyser un projet JavaScript/Node déjà présent :

- `work/tp1-npm-audit`

### Étape 4 — Préparer la configuration de scan

Créer (ou adapter) un fichier `sonar-project.properties` à la racine du projet scanné, par exemple :

```properties
sonar.projectKey=tp-devsecops
sonar.projectName=TP DevSecOps
sonar.sources=.
sonar.exclusions=**/node_modules/**,**/pdf/**,**/preuves/**
```

Fichier utilisé dans ce TP :

- `work/tp1-npm-audit/sonar-project.properties`

### Étape 5 — Lancer le scanner

Deux méthodes possibles :

- **SonarScanner local** (si installé)
- **SonarScanner via Docker** (recommandé car reproductible)

Exemple (scanner Docker) :

```bash
docker run --rm ^
  -e SONAR_HOST_URL="http://host.docker.internal:9000" ^
  -e SONAR_TOKEN="<TOKEN>" ^
  -v "%cd%:/usr/src" ^
  sonarsource/sonar-scanner-cli
```

Pourquoi un token : c’est l’authentification recommandée pour exécuter des scans depuis des runners/CI.

Preuve (logs du scan) :

- `preuves/sonarqube/05b_scan.txt`

Extrait important (succès) :

```text
ANALYSIS SUCCESSFUL, you can find the results at: http://host.docker.internal:9000/dashboard?id=tp-devsecops
EXECUTION SUCCESS
```

## 5. Résultats attendus (dans SonarQube)

Dans l’interface SonarQube, pour le projet analysé :

- tableau de bord (issues, vulnerabilities, hotspots, code smells)
- **Quality Gate** (pass/fail)
- détails par fichier et règles déclenchées

## 6. Preuves à inclure dans le rendu

Pour un rendu “pro”, joindre :

- capture/mention de l’URL SonarQube : `http://127.0.0.1:9000`
- preuve “docker compose up” (sortie terminal)
- preuve que le projet apparaît dans SonarQube (nom + metrics)
- preuve du scan (commande + logs)

## 7. Annexes (implémentation)

- Compose : `work/tp3-sonarqube/docker-compose.yml`
- Scripts : `work/tp3-sonarqube/start.ps1` / `stop.ps1`
