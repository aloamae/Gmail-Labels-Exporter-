# 📧 Gmail Agent MindsDB - Documentation Complète

> Agent IA intelligent pour classification automatique d'emails Gmail avec Gemini 2.0 Flash

**Adapté à votre infrastructure:** `/opt/home-automation/mindsdb`

---

## 🎯 Vue d'ensemble

Ce projet transforme votre Gmail en système intelligent de classification et d'analyse automatique d'emails grâce à MindsDB et Google Gemini 2.0 Flash.

### Fonctionnalités

✅ **Classification automatique** - Les emails sont automatiquement rangés dans vos 108 libellés  
✅ **Recherche sémantique** - "Trouve tous les emails sur le projet Marty" (même sans le mot explicite)  
✅ **Résumés automatiques** - Résumés quotidiens (19h20), hebdomadaires (19h30 vendredi), week-end (19h30 dimanche)  
✅ **Alertes intelligentes** - Notifications sur emails importants (impôts, URSSAF, factures)  
✅ **Suggestions de réponses** - Propositions de réponses générées par IA  
✅ **Agent conversationnel** - "Résume mes emails Futuring Lab de novembre"

---

## 📋 Architecture

```
PostgreSQL (port 15432)
    ↓
┌─────────────────────────────┐
│  Base: gmail_agent          │
│  - emails (métadonnées)     │
│  - labels (108 libellés)    │
│  - email_labels (mapping)   │
│  - classification_rules     │
│  - ai_interactions          │
└─────────────────────────────┘
    ↓
MindsDB (ports 47334-47335)
    ↓
Google Gemini 2.0 Flash
    ↓
Gmail API (OAuth2)
```

---

## 🗂️ Structure du projet

```
/opt/home-automation/mindsdb/gmail-agent/
├── README_GMAIL_AGENT.md           ← Ce fichier
├── QUICKSTART.md                   ← Démarrage rapide 10 min
│
├── database/
│   ├── 01-schema.sql               ← Schéma PostgreSQL complet
│   ├── 02-seed-labels.sql          ← 108 libellés hiérarchiques
│   ├── 03-seed-rules.sql           ← Règles de classification
│   └── README.md
│
├── mindsdb-config/
│   ├── 01-create-database.sql      ← Connexion PostgreSQL
│   ├── 02-create-model.sql         ← Modèle Gemini 2.0 Flash
│   ├── 03-create-knowledge-base.sql ← Base de connaissances
│   ├── 04-create-agent.sql         ← Agent conversationnel
│   ├── 05-scheduled-jobs.sql       ← Résumés planifiés
│   └── README.md
│
├── scripts/
│   ├── import_gmail.py             ← Import initial Gmail → PostgreSQL
│   ├── sync_continuous.py          ← Synchronisation continue
│   ├── test_agent.py               ← Tester l'agent
│   ├── requirements.txt            ← Dépendances Python
│   └── README.md
│
├── credentials/
│   └── credentials.json            ← Vos credentials Gmail API
│
└── examples/
    ├── 01-classification.md        ← Exemples classification
    ├── 02-recherche.md             ← Exemples recherche
    ├── 03-resumes.md               ← Exemples résumés
    └── 04-alertes.md               ← Exemples alertes
```

---

## 🚀 Installation

### Prérequis

Votre infrastructure est déjà en place :
- ✅ Docker + Docker Compose
- ✅ PostgreSQL 16.4 (conteneur `postgres`)
- ✅ MindsDB latest (conteneur `mindsdb`)
- ✅ Adminer (port 8080)
- ✅ Fichier `credentials.json` Gmail API

### Démarrage rapide

**Suivez le [QUICKSTART.md](QUICKSTART.md) pour une installation en 10 minutes.**

Ou continuez ci-dessous pour une explication détaillée.

---

## 📖 Guide d'installation détaillé

### ÉTAPE 1 : Préparer l'environnement

```bash
# Aller dans votre répertoire MindsDB
cd /opt/home-automation/mindsdb

# Créer le répertoire du projet
mkdir -p gmail-agent
cd gmail-agent

# Créer la structure
mkdir -p database mindsdb-config scripts credentials examples
```

### ÉTAPE 2 : Copier les fichiers du projet

Copiez tous les fichiers fournis dans la structure ci-dessus.

### ÉTAPE 3 : Configurer Gmail API

```bash
# Copier votre credentials.json
cp /chemin/vers/credentials.json ./credentials/

# Vérifier
ls -la credentials/
```

### ÉTAPE 4 : Créer la base de données

```bash
# Se connecter au conteneur PostgreSQL
docker exec -it postgres psql -U postgres

# Créer la base de données
CREATE DATABASE gmail_agent;

# Vérifier
\l

# Quitter
\q

# Charger le schéma
docker exec -i postgres psql -U postgres -d gmail_agent < database/01-schema.sql

# Charger les 108 libellés
docker exec -i postgres psql -U postgres -d gmail_agent < database/02-seed-labels.sql

# Charger les règles de classification
docker exec -i postgres psql -U postgres -d gmail_agent < database/03-seed-rules.sql
```

**Vérifier via Adminer :**
- URL: http://localhost:8080
- Serveur: postgres
- Utilisateur: postgres
- Mot de passe: postgres
- Base: gmail_agent

### ÉTAPE 5 : Installer les dépendances Python

```bash
pip3 install -r scripts/requirements.txt
```

### ÉTAPE 6 : Importer vos emails Gmail

```bash
# Import des 1000 derniers emails (rapide pour tester)
python3 scripts/import_gmail.py --limit 1000

# OU import de TOUS vos emails (plus long, ~30 min)
python3 scripts/import_gmail.py --all

# Vérifier l'import
docker exec -it postgres psql -U postgres -d gmail_agent -c "SELECT COUNT(*) FROM emails;"
```

### ÉTAPE 7 : Configurer MindsDB

```bash
# Se connecter à MindsDB via MySQL client
docker exec -it mindsdb mysql -h 127.0.0.1 --port 47335 -u mindsdb

# Dans MindsDB, exécuter les commandes SQL
```

**Commande 1 : Connexion PostgreSQL**

```sql
CREATE DATABASE gmail_db
WITH ENGINE = 'postgres',
PARAMETERS = {
    "host": "postgres",
    "port": 5432,
    "database": "gmail_agent",
    "user": "postgres",
    "password": "postgres"
};

-- Vérifier
SHOW DATABASES;
```

**Commande 2 : Créer le modèle Gemini**

```sql
CREATE ML_ENGINE gemini_engine
FROM gemini
USING
    gemini_api_key = 'VOTRE_CLE_API_GOOGLE';

-- Créer le modèle de classification
CREATE MODEL mindsdb.gmail_classifier
PREDICT label
USING
    engine = 'gemini_engine',
    model_name = 'gemini-2.0-flash-exp',
    provider = 'google',
    prompt_template = 'Classifie cet email dans un de ces libellés: {{labels}}. 
    Email de: {{sender}}
    Sujet: {{subject}}
    Contenu: {{snippet}}';
```

**Commande 3 : Créer la Knowledge Base**

```sql
CREATE KNOWLEDGE_BASE gmail_kb
USING
    model = 'gmail_classifier',
    storage = gmail_db.emails;

-- Vérifier
SELECT * FROM mindsdb.knowledge_bases;
```

**Commande 4 : Créer l'agent**

```sql
CREATE AGENT gmail_agent
USING
    model = 'gmail_classifier',
    skills = ['gmail_kb'],
    description = 'Agent intelligent pour classification et recherche d\'emails Gmail';

-- Vérifier
SELECT * FROM mindsdb.agents;
```

**Commande 5 : Créer les résumés planifiés**

```sql
-- Résumé quotidien (19h20)
CREATE JOB daily_digest
CRON '20 19 * * *'
AS
    INSERT INTO gmail_db.email_summaries (summary_type, summary_text, generated_at)
    SELECT 
        'daily' as summary_type,
        (SELECT response FROM gmail_agent 
         WHERE query = 'Résume les emails importants du jour par catégorie') as summary_text,
        NOW() as generated_at;

-- Résumé hebdomadaire (vendredi 19h30)
CREATE JOB weekly_digest
CRON '30 19 * * 5'
AS
    INSERT INTO gmail_db.email_summaries (summary_type, summary_text, generated_at)
    SELECT 
        'weekly' as summary_type,
        (SELECT response FROM gmail_agent 
         WHERE query = 'Résumé hebdomadaire complet') as summary_text,
        NOW() as generated_at;

-- Résumé week-end (dimanche 19h30)
CREATE JOB weekend_digest
CRON '30 19 * * 0'
AS
    INSERT INTO gmail_db.email_summaries (summary_type, summary_text, generated_at)
    SELECT 
        'weekend' as summary_type,
        (SELECT response FROM gmail_agent 
         WHERE query = 'Résumé du week-end') as summary_text,
        NOW() as generated_at;

-- Vérifier
SELECT * FROM mindsdb.jobs;
```

---

## 🎓 Utilisation

### Classification automatique

```bash
python3 scripts/test_agent.py --query "Classifie les derniers emails non classifiés"
```

### Recherche sémantique

```bash
# Recherche par projet
python3 scripts/test_agent.py --query "Trouve tous les emails sur le projet Marty"

# Recherche temporelle
python3 scripts/test_agent.py --query "Quels emails importants cette semaine?"

# Recherche par catégorie
python3 scripts/test_agent.py --query "Résume les emails FINANCES de ce mois"
```

### Résumés

```bash
# Résumé du jour
python3 scripts/test_agent.py --query "Résume mes emails du jour"

# Résumé par catégorie
python3 scripts/test_agent.py --query "Résume les emails PRO/FUTURING_LAB"

# Voir les résumés planifiés
docker exec -it postgres psql -U postgres -d gmail_agent -c "SELECT * FROM email_summaries ORDER BY generated_at DESC LIMIT 10;"
```

### Alertes

Les alertes sont configurées dans la table `alerts`. Exemple :

```sql
INSERT INTO alerts (alert_name, alert_type, conditions, notification_method, is_active)
VALUES (
    'Impots urgents',
    'keyword',
    '{"keywords": ["impayé", "échéance", "mise en demeure"], "senders": ["@impots.gouv.fr", "@urssaf.fr"]}',
    'email',
    true
);
```

---

## 🔄 Synchronisation continue

Pour que les nouveaux emails soient automatiquement importés et classifiés :

```bash
# Lancer la sync en arrière-plan
nohup python3 scripts/sync_continuous.py > sync.log 2>&1 &

# Vérifier que ça tourne
ps aux | grep sync_continuous

# Voir les logs en temps réel
tail -f sync.log

# Arrêter la sync
pkill -f sync_continuous
```

---

## 📊 Base de données

### Tables principales

| Table | Description | Lignes |
|-------|-------------|--------|
| `emails` | Métadonnées emails | ~3000+ |
| `labels` | 108 libellés hiérarchiques | 108 |
| `email_labels` | Association emails ↔ labels | ~5000+ |
| `classification_rules` | Règles auto | ~50 |
| `email_summaries` | Résumés générés | Croissant |
| `alerts` | Alertes configurées | Variable |

### Vues utiles

```sql
-- Emails non lus
SELECT * FROM v_unread_emails;

-- Stats par catégorie
SELECT * FROM v_category_summary;

-- Emails sans réponse depuis 5+ jours
SELECT * FROM v_pending_responses;
```

---

## 🛠️ Maintenance

### Vérifier l'état du système

```bash
# PostgreSQL
docker exec -it postgres psql -U postgres -d gmail_agent -c "SELECT COUNT(*) FROM emails;"

# MindsDB
docker exec -it mindsdb mysql -h 127.0.0.1 --port 47335 -u mindsdb -e "SELECT * FROM mindsdb.agents;"

# Logs MindsDB
docker logs mindsdb --tail 50

# Logs PostgreSQL
docker logs postgres --tail 50
```

### Nettoyer les vieux emails

```sql
-- Supprimer les emails de plus d'un an sans libellé
DELETE FROM emails 
WHERE received_date < NOW() - INTERVAL '1 year'
AND email_id NOT IN (SELECT DISTINCT email_id FROM email_labels);
```

### Sauvegarder la base

```bash
# Dump complet
docker exec postgres pg_dump -U postgres gmail_agent > backup_gmail_agent_$(date +%Y%m%d).sql

# Restaurer
docker exec -i postgres psql -U postgres -d gmail_agent < backup_gmail_agent_20241214.sql
```

---

## 🔍 Exemples concrets

### Exemple 1 : Classification d'un email Boursorama

**Email reçu :**
- De: `noreply@boursorama.fr`
- Sujet: "Votre relevé de compte de décembre"

**Classification automatique :**
- Libellé: `FINANCES/BANQUES/Boursorama`
- Confidence: 0.98
- Assigned by: `ai`

### Exemple 2 : Recherche sémantique

**Requête utilisateur :**
```
"Trouve tous les emails parlant du Module Vote"
```

**Résultat :**
```
6 emails trouvés:
1. "Livraison Module Vote confirmée" (PRO/FUTURING_LAB/Projets/Marty)
2. "Retour sur le module de vote" (PRO/FUTURING_LAB/ThinkTank)
3. "Tests du module vote" (PRO/FUTURING_LAB/Dev)
...
```

### Exemple 3 : Résumé quotidien automatique

**Généré chaque jour à 19h20 :**

```
📊 Résumé du 14 décembre 2024

🔴 URGENT (3):
- EDF: Facture impayée (échéance: 20/12) [FINANCES/UTILITIES/Energie/EDF]
- Boursorama: Mouvement inhabituel sur compte [FINANCES/BANQUES/Boursorama]
- URSSAF: Déclaration à faire avant le 15/12 [PRO/FREELANCE/Autoentrepreneur]

🟡 IMPORTANT (5):
- Futuring Lab: Livraison Module Vote confirmée [PRO/FUTURING_LAB/Projets/Marty]
- Amazon: Colis livré [ACHATS/MARKETPLACES/Amazon]
- Yamaha: Rappel entretien MT09 [VEHICULES/MOTOS/Route/Yamaha/MT09]
...

ℹ️ INFO (12):
- Newsletters, confirmations, publicités

📈 STATISTIQUES:
- Total emails: 20
- Non lus: 8
- Nécessitent réponse: 3
```

---

## 🔐 Sécurité

### Credentials Gmail

```bash
# Les credentials sont stockés dans:
./credentials/credentials.json  # API key (à garder secret)
./credentials/token.pickle       # Token OAuth (généré automatiquement)

# Permissions requises:
# - gmail.readonly (lecture emails)
# - gmail.modify (ajout/suppression labels)
```

### Base de données

```bash
# Accès PostgreSQL restreint au réseau Docker
# User: postgres / Password: postgres (à changer en production)
```

---

## ❓ FAQ

### Q: Combien de temps prend l'import initial ?
**R:** 
- 1000 emails: ~2-3 minutes
- 10000 emails: ~20-30 minutes
- Tous les emails (50000+): ~2-3 heures

### Q: Est-ce que MindsDB modifie mes emails Gmail ?
**R:** Non, MindsDB ne modifie que les libellés. Le contenu des emails reste inchangé.

### Q: Puis-je utiliser un autre modèle que Gemini ?
**R:** Oui, vous pouvez utiliser OpenAI GPT-4, Claude, Llama, etc. Modifiez simplement le fichier `02-create-model.sql`.

### Q: Comment désactiver les résumés automatiques ?
**R:** 
```sql
-- Dans MindsDB
DROP JOB daily_digest;
DROP JOB weekly_digest;
DROP JOB weekend_digest;
```

### Q: Les résumés sont-ils envoyés par email ?
**R:** Par défaut non, ils sont stockés dans la table `email_summaries`. Vous pouvez configurer un envoi par email en ajoutant une action dans le JOB.

---

## 🐛 Dépannage

### Problème : Import Gmail bloqué

```bash
# Supprimer le token et re-authentifier
rm credentials/token.pickle
python3 scripts/import_gmail.py --limit 10
```

### Problème : MindsDB ne se connecte pas à PostgreSQL

```bash
# Vérifier le réseau Docker
docker network inspect home-automation_ha_net

# Vérifier que les conteneurs sont sur le même réseau
docker inspect postgres | grep NetworkMode
docker inspect mindsdb | grep NetworkMode
```

### Problème : Classification ne fonctionne pas

```bash
# Vérifier que le modèle est créé
docker exec -it mindsdb mysql -h 127.0.0.1 --port 47335 -u mindsdb -e "SELECT * FROM mindsdb.models;"

# Tester manuellement
docker exec -it mindsdb mysql -h 127.0.0.1 --port 47335 -u mindsdb -e "SELECT * FROM gmail_classifier WHERE sender='test@example.com';"
```

---

## 📚 Ressources

- [Documentation MindsDB](https://docs.mindsdb.com)
- [Gmail API Python](https://developers.google.com/gmail/api/guides)
- [Google Gemini](https://ai.google.dev/gemini-api/docs)
- [PostgreSQL 16](https://www.postgresql.org/docs/16/)

---

## 🤝 Support

Pour toute question :
1. Consultez les exemples dans `examples/`
2. Vérifiez les logs : `docker logs mindsdb`
3. Vérifiez la base : Adminer sur http://localhost:8080

---

**Version:** 1.0  
**Date:** Décembre 2024  
**Infrastructure:** Docker + PostgreSQL 16.4 + MindsDB latest + Gemini 2.0 Flash
