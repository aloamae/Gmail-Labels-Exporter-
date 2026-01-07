# ⚡ QUICKSTART - Agent Gmail MindsDB

> Démarrage ultra-rapide en 10 minutes - Adapté à votre setup `/opt/home-automation/mindsdb`

---

## 🎯 Ce que vous allez obtenir

- ✅ Classification automatique de vos emails Gmail
- ✅ Recherche sémantique intelligente
- ✅ Résumés automatiques quotidiens (19h20, 19h30)
- ✅ Alertes sur emails importants
- ✅ Agent IA avec Gemini 2.0 Flash

---

## 📋 PRÉREQUIS (Déjà en place chez vous !)

- ✅ Docker + Docker Compose (installé)
- ✅ PostgreSQL 16.4 (conteneur `postgres` actif)
- ✅ MindsDB latest (conteneur `mindsdb` actif)
- ✅ Adminer (conteneur `adminer` sur port 8080)
- ✅ Fichier `credentials.json` Gmail API

---

## 🚀 INSTALLATION EN 5 ÉTAPES

### ÉTAPE 1 : Cloner le projet (30 secondes)

```bash
cd /opt/home-automation/mindsdb
mkdir -p gmail-agent
cd gmail-agent

# Copier tous les fichiers du projet ici
# (Les fichiers fournis : database/, mindsdb-config/, scripts/, etc.)
```

### ÉTAPE 2 : Configurer credentials Gmail (1 min)

```bash
# Copier votre fichier credentials.json existant
mkdir -p credentials
cp /chemin/vers/votre/credentials.json ./credentials/

# Vérifier
ls -la credentials/
# Devrait afficher: credentials.json
```

### ÉTAPE 3 : Créer la base de données (2 min)

```bash
# Se connecter au conteneur PostgreSQL
docker exec -it postgres psql -U postgres

# Dans psql, créer la base
CREATE DATABASE gmail_agent;
\c gmail_agent

# Quitter psql
\q

# Charger le schéma et les données
docker exec -i postgres psql -U postgres -d gmail_agent < database/01-schema.sql
docker exec -i postgres psql -U postgres -d gmail_agent < database/02-seed-labels.sql
docker exec -i postgres psql -U postgres -d gmail_agent < database/03-seed-rules.sql

# Vérifier via Adminer
# URL: http://localhost:8080
# Serveur: postgres
# User: postgres
# Password: postgres
# Base: gmail_agent
```

### ÉTAPE 4 : Importer vos emails Gmail (5 min)

```bash
# Installer les dépendances Python
pip3 install -r scripts/requirements.txt

# Importer les 1000 derniers emails (rapide pour tester)
python3 scripts/import_gmail.py --limit 1000

# OU importer TOUS vos emails (plus long)
python3 scripts/import_gmail.py --all

# Vérifier dans Adminer
# Table: emails (devrait contenir vos emails)
```

### ÉTAPE 5 : Configurer MindsDB (2 min)

```bash
# Se connecter à MindsDB
docker exec -it mindsdb mysql -h 127.0.0.1 --port 47335 -u mindsdb

# Dans MindsDB, exécuter les commandes SQL

# 1. Connecter PostgreSQL
SOURCE /mindsdb/gmail-agent/mindsdb-config/01-create-database.sql;

# 2. Créer le modèle Gemini
SOURCE /mindsdb/gmail-agent/mindsdb-config/02-create-model.sql;

# 3. Créer la Knowledge Base
SOURCE /mindsdb/gmail-agent/mindsdb-config/03-create-knowledge-base.sql;

# 4. Créer l'agent
SOURCE /mindsdb/gmail-agent/mindsdb-config/04-create-agent.sql;

# 5. Créer les résumés planifiés
SOURCE /mindsdb/gmail-agent/mindsdb-config/05-scheduled-jobs.sql;

# Quitter MindsDB
exit;
```

---

## ✅ VÉRIFICATION

### Test 1 : Vérifier la base de données

```bash
docker exec -it postgres psql -U postgres -d gmail_agent -c "SELECT COUNT(*) FROM emails;"
# Devrait afficher le nombre d'emails importés

docker exec -it postgres psql -U postgres -d gmail_agent -c "SELECT COUNT(*) FROM labels;"
# Devrait afficher: 108
```

### Test 2 : Tester l'agent MindsDB

```bash
python3 scripts/test_agent.py --query "Quels emails importants cette semaine?"
```

---

## 🎓 PREMIERS CAS D'USAGE

### 1. Classification automatique

```bash
python3 scripts/test_agent.py --query "Classifie le dernier email de boursorama.fr"
```

**Résultat attendu :**
```
✅ Email classifié dans: FINANCES/BANQUES/Boursorama
Confidence: 0.95
```

### 2. Recherche sémantique

```bash
python3 scripts/test_agent.py --query "Trouve tous les emails sur le projet Futuring Lab"
```

**Résultat attendu :**
```
📧 16 emails trouvés
- Projet MarioLab: 6 emails
- Module Vote: 4 emails
- ThinkTank: 6 emails
```

### 3. Résumé automatique

```bash
python3 scripts/test_agent.py --query "Résume mes emails importants du jour"
```

**Résultat attendu :**
```
📊 Résumé du 14 décembre 2024

URGENT (3):
- EDF: Facture impayée (échéance: 20/12)
- Boursorama: Mouvement inhabituel sur compte
- URSSAF: Déclaration à faire avant le 15/12

IMPORTANT (5):
- Futuring Lab: Livraison Module Vote confirmée
- ...
```

---

## 📊 RÉSUMÉS PLANIFIÉS

Vos résumés sont automatiquement programmés :

- **19h20 tous les jours** : Résumé quotidien
- **19h30 tous les vendredis** : Digest hebdomadaire
- **19h30 tous les dimanches** : Résumé du week-end

Ils seront envoyés dans la table `digest_history` et peuvent être configurés pour envoi par email.

---

## 🔧 SYNCHRONISATION CONTINUE

Pour que les nouveaux emails soient automatiquement classifiés :

```bash
# Lancer la sync en arrière-plan
nohup python3 scripts/sync_continuous.py > sync.log 2>&1 &

# Vérifier que ça tourne
ps aux | grep sync_continuous

# Voir les logs
tail -f sync.log
```

---

## 🌐 INTERFACE ADMINER

Accéder à vos données :

```
URL: http://localhost:8080
Serveur: postgres
Utilisateur: postgres
Mot de passe: postgres
Base de données: gmail_agent
```

**Tables principales :**
- `emails` - Vos emails
- `labels` - Les 108 libellés
- `email_labels` - Classifications
- `email_summaries` - Résumés générés
- `alerts` - Alertes configurées

---

## 📚 ALLER PLUS LOIN

### Consulter les exemples

```bash
# Exemples de classification
cat examples/01-classification.md

# Exemples de recherche
cat examples/02-recherche.md

# Exemples de résumés
cat examples/03-resumes.md

# Exemples d'alertes
cat examples/04-alertes.md
```

### Lire la documentation complète

```bash
cat README_GMAIL_AGENT.md
```

---

## ❓ DÉPANNAGE

### Problème : "No module named 'google'"

```bash
pip3 install --upgrade google-api-python-client google-auth-httplib2 google-auth-oauthlib
```

### Problème : "Connection refused" PostgreSQL

```bash
# Vérifier que PostgreSQL tourne
docker ps | grep postgres

# Redémarrer si nécessaire
docker restart postgres
```

### Problème : MindsDB ne répond pas

```bash
# Vérifier les logs
docker logs mindsdb

# Redémarrer si nécessaire
docker restart mindsdb
```

### Problème : Credentials Gmail invalides

```bash
# Supprimer le cache
rm -f credentials/token.pickle

# Re-lancer l'import (navigateur s'ouvrira)
python3 scripts/import_gmail.py --limit 10
```

---

## 🎉 FÉLICITATIONS !

Votre agent Gmail MindsDB est opérationnel !

**Prochaines étapes suggérées :**
1. ✅ Configurer des alertes personnalisées
2. ✅ Créer des règles de classification avancées
3. ✅ Explorer les résumés automatiques
4. ✅ Tester la recherche sémantique

---

**Temps total : ~10 minutes**  
**Dernière mise à jour : Décembre 2024**
