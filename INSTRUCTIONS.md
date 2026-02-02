# Instructions d'installation et d'utilisation

Guide complet pour installer et utiliser Gmail Labels Exporter & Claude Toolkit

## Table des matières

1. [Prérequis](#prérequis)
2. [Installation](#installation)
3. [Configuration Google Cloud](#configuration-google-cloud)
4. [Première utilisation](#première-utilisation)
5. [Utilisation avancée](#utilisation-avancée)
6. [Pipeline d'automatisation](#pipeline-dautomatisation)
7. [Dépannage](#dépannage)

---

## Prérequis

### Système d'exploitation
- Windows 10/11
- macOS 10.14+
- Linux (Ubuntu, Debian, Fedora, etc.)

### Logiciels requis
- **Python 3.7 ou supérieur**
  - Windows: Téléchargez sur [python.org](https://www.python.org/downloads/)
  - macOS: `brew install python3`
  - Linux: `sudo apt install python3 python3-pip` (Ubuntu/Debian)

- **pip** (gestionnaire de paquets Python)
  - Généralement installé avec Python
  - Vérifiez avec: `python -m pip --version` (Windows) ou `pip3 --version` (macOS/Linux)

### Compte Google
- Un compte Gmail actif
- Accès à [Google Cloud Console](https://console.cloud.google.com)

---

## Installation

### Méthode 1: Installation automatique (Recommandé)

#### Windows
1. Téléchargez le projet (ZIP ou git clone)
2. Double-cliquez sur `run_windows.bat`
3. Le script installera automatiquement les dépendances

#### macOS / Linux
1. Téléchargez le projet
2. Ouvrez un terminal dans le dossier du projet
3. Exécutez:
   ```bash
   chmod +x run_unix.sh
   ./run_unix.sh
   ```

### Méthode 2: Installation manuelle

1. **Installer les dépendances Python**

   Windows:
   ```powershell
   pip install -r requirements.txt
   ```

   macOS/Linux:
   ```bash
   pip3 install -r requirements.txt
   ```

2. **Vérifier l'installation**
   ```bash
   python -c "import googleapiclient; print('OK')"
   ```

---

## Configuration Google Cloud

Cette étape est **OBLIGATOIRE** pour que le script fonctionne.

### Étape 1: Créer un projet Google Cloud

1. Allez sur [Google Cloud Console](https://console.cloud.google.com)
2. Cliquez sur "Sélectionner un projet" en haut
3. Cliquez sur "Nouveau projet"
4. Nommez-le (ex: "Gmail Labels Exporter")
5. Cliquez sur "Créer"

### Étape 2: Activer l'API Gmail

1. Dans votre projet, allez dans "APIs & Services" > "Bibliothèque"
2. Recherchez "Gmail API"
3. Cliquez sur "Gmail API"
4. Cliquez sur "Activer"

### Étape 3: Créer des identifiants OAuth 2.0

1. Allez dans "APIs & Services" > "Identifiants"
2. Cliquez sur "Créer des identifiants" > "ID client OAuth"
3. Si demandé, configurez l'écran de consentement:
   - Type d'utilisateur: **Externe**
   - Nom de l'application: "Gmail Labels Exporter"
   - Email d'assistance: votre email
   - Cliquez sur "Enregistrer et continuer"
   - Portées: Ignorez cette étape (cliquez "Enregistrer et continuer")
   - Utilisateurs test: Ajoutez votre email Gmail
   - Cliquez sur "Enregistrer et continuer"
4. Revenez à "Identifiants" > "Créer des identifiants" > "ID client OAuth"
5. Type d'application: **Application de bureau**
6. Nom: "Gmail Labels Exporter Client"
7. Cliquez sur "Créer"

### Étape 4: Télécharger le fichier credentials.json

1. Après création, cliquez sur "Télécharger JSON"
2. **IMPORTANT**: Renommez le fichier en `credentials.json`
3. **IMPORTANT**: Placez `credentials.json` à la racine du projet
   ```
   gmail-labels-exporter/
   ├── credentials.json  ← ICI
   ├── gmail_labels_exporter.py
   ├── requirements.txt
   └── ...
   ```

---

## Première utilisation

### Lancer le script

#### Windows
1. Double-cliquez sur `run_windows.bat`

#### macOS / Linux
```bash
./run_unix.sh
```

#### Ou directement avec Python
```bash
python gmail_labels_exporter.py
```

### Processus d'authentification OAuth

1. **Le navigateur s'ouvre automatiquement**
   - Si ce n'est pas le cas, copiez l'URL affichée dans le terminal

2. **Connectez-vous à votre compte Gmail**
   - Choisissez le compte Gmail dont vous voulez exporter les libellés

3. **Écran d'avertissement Google**
   - Vous verrez "Cette application n'est pas vérifiée par Google"
   - C'est normal car c'est votre propre application
   - Cliquez sur "Paramètres avancés"
   - Cliquez sur "Accéder à [nom du projet] (non sécurisé)"

4. **Autoriser les permissions**
   - L'application demande l'accès en lecture seule à Gmail
   - Cliquez sur "Autoriser"

5. **Retour au script**
   - Le navigateur affiche "Authentification réussie"
   - Revenez au terminal
   - Le script commence l'export

### Résultats

Le script crée 3 fichiers:

1. **gmail_labels.txt** - Liste formatée et lisible
2. **gmail_labels.csv** - Pour Excel/Google Sheets
3. **gmail_labels.json** - Données brutes pour traitement

Ces fichiers sont créés dans:
- Le dossier racine du projet (par défaut)
- Le dossier `outputs/` si vous utilisez les exemples

---

## Utilisation avancée

### Pipeline d'Automatisation

Le projet inclut un pipeline automatisé. Voir [Pipeline d'automatisation](#pipeline-dautomatisation) pour plus de détails.

### Pipeline d'Automatisation

Le projet inclut un pipeline automatisé. Voir [Pipeline d'automatisation](#pipeline-dautomatisation) pour plus de détails.

### Utiliser le module claude_helper

```python
from claude_helper import analyser_labels_avec_claude
import json

# Charger les libellés
with open('gmail_labels.json', 'r') as f:
    labels = json.load(f)

# Créer un prompt pour Claude
prompt = analyser_labels_avec_claude(
    labels,
    "Suggère une meilleure organisation de mes libellés"
)

print(prompt['prompt'])
```

### Exemples fournis

#### example_usage.py
Montre comment réutiliser les fonctions d'export:
```bash
python Scripts/example_usage.py
```

#### example_claude_integration.py
Démontre l'intégration avec Claude:
```bash
python Scripts/example_claude_integration.py
```


## Pipeline d'Automatisation

### Vue d'ensemble

Le projet inclut un pipeline automatisé orchestré via `mcp-hub/agent.yaml` qui exécute 6 étapes pour analyser et organiser vos libellés Gmail.

### Étapes du pipeline

1. **gap_analyzer** - Analyse les gaps dans les libellés Gmail
2. **migration_decider** - Décide des stratégies de migration  
3. **gmail_migration** - Migre les données Gmail vers une structure locale
4. **gmail_cleanup** - Nettoie les libellés vides ou obsolètes
5. **prompt_extractor** - Extrait les prompts réutilisables
6. **prompt_librarian** - Catalogue les prompts dans une bibliothèque

### Exécuter le pipeline

```bash
# Avec Claude Code CLI et le skill personnalisé
claude /pipeline

# Ou manuellement, étape par étape
python Agents/ANALYSE-DES-GAPS/analyse_gaps.py
python Gmail_Docs/Nettoyage/nettoyage_labels_vides.py
```

### Documentation complète

Consultez **[docs/README.md](docs/README.md)** pour:
- 📋 Chronologie détaillée de l'exécution
- ❌ Problèmes rencontrés et ✅ solutions  
- 📈 Statistiques d'exécution par étape
- 🛠️ Architecture complète du pipeline


## Pipeline d'Automatisation

### Vue d'ensemble

Le projet inclut un pipeline automatisé orchestré via `mcp-hub/agent.yaml` qui exécute 6 étapes pour analyser et organiser vos libellés Gmail.

### Étapes du pipeline

1. **gap_analyzer** - Analyse les gaps dans les libellés Gmail
2. **migration_decider** - Décide des stratégies de migration  
3. **gmail_migration** - Migre les données Gmail vers une structure locale
4. **gmail_cleanup** - Nettoie les libellés vides ou obsolètes
5. **prompt_extractor** - Extrait les prompts réutilisables
6. **prompt_librarian** - Catalogue les prompts dans une bibliothèque

### Exécuter le pipeline

```bash
# Avec Claude Code CLI et le skill personnalisé
claude /pipeline

# Ou manuellement, étape par étape
python Agents/ANALYSE-DES-GAPS/analyse_gaps.py
python Gmail_Docs/Nettoyage/nettoyage_labels_vides.py
```

### Documentation complète

Consultez **[docs/README.md](docs/README.md)** pour:
- Chronologie détaillée de l'exécution
- Problèmes rencontrés et solutions  
- Statistiques d'exécution par étape
- Architecture complète du pipeline

---

## Dépannage

### Erreur: "credentials.json introuvable"

**Solution**:
1. Vérifiez que `credentials.json` est à la racine du projet
2. Vérifiez le nom exact du fichier (pas `credentials (1).json`)
3. Relisez la section [Configuration Google Cloud](#configuration-google-cloud)

### Erreur: "Module google not found"

**Solution**:
```bash
# Windows
pip install -r requirements.txt

# macOS/Linux
pip3 install -r requirements.txt
```

### Erreur: "Access denied" ou "Invalid grant"

**Causes possibles**:
1. Votre email n'est pas dans les "Utilisateurs test" sur Google Cloud
2. Le token a expiré

**Solution**:
1. Ajoutez votre email dans "Utilisateurs test" sur Google Cloud Console
2. Supprimez `token.pickle` et réessayez
3. Vérifiez que vous utilisez le bon compte Gmail

### Le navigateur ne s'ouvre pas pour l'authentification

**Solution**:
1. Copiez l'URL affichée dans le terminal
2. Collez-la dans votre navigateur
3. Suivez le processus d'authentification
4. Revenez au terminal

### Erreur: "API not enabled"

**Solution**:
1. Allez sur [Google Cloud Console](https://console.cloud.google.com)
2. Sélectionnez votre projet
3. Allez dans "APIs & Services" > "Bibliothèque"
4. Recherchez "Gmail API"
5. Cliquez sur "Activer"

### Erreur Python sur Windows: "python n'est pas reconnu"

**Solution**:
1. Réinstallez Python depuis [python.org](https://www.python.org/downloads/)
2. **IMPORTANT**: Cochez "Add Python to PATH" pendant l'installation
3. Redémarrez votre terminal/invite de commandes

### Erreur: "Permission denied" sur macOS/Linux

**Solution**:
```bash
chmod +x run_unix.sh
chmod +x Scripts/*.py
```

### Les libellés système apparaissent en anglais

**Normal**: Les libellés système Gmail (INBOX, SENT, TRASH, etc.) sont toujours en anglais dans l'API, même si votre interface Gmail est en français.

### Le script est lent

**Normal**: Si vous avez beaucoup de libellés (500+), l'export peut prendre quelques secondes. L'API Gmail a des limites de débit.

---

## Sécurité et Vie Privée

### Que fait ce script avec mes données?

- **Lecture seule**: Le script ne peut QUE lire les libellés
- **Aucun accès aux emails**: Il ne lit PAS le contenu de vos emails
- **Aucune modification**: Il ne peut PAS créer/modifier/supprimer des libellés
- **Stockage local**: Toutes les données restent sur votre ordinateur
- **Aucun envoi**: Aucune donnée n'est envoyée à des serveurs tiers

### Fichiers sensibles

**À garder privés** (déjà dans .gitignore):
- `credentials.json` - Identifiants OAuth
- `token.pickle` - Token d'authentification
- `gmail_labels.json` - Vos données Gmail

**Ne partagez JAMAIS** ces fichiers sur GitHub, forums, etc.

### Révoquer l'accès

Pour révoquer l'accès du script à votre Gmail:
1. Allez sur [myaccount.google.com/permissions](https://myaccount.google.com/permissions)
2. Trouvez votre application "Gmail Labels Exporter"
3. Cliquez sur "Supprimer l'accès"

---

## Support et Contribution

### Besoin d'aide?

1. Consultez d'abord cette documentation
2. Vérifiez la section [Dépannage](#dépannage)
3. Consultez le README.md pour des exemples
4. Consultez CLAUDE.md pour l'intégration IA

### Signaler un bug

Si vous rencontrez un problème:
1. Vérifiez qu'il n'est pas dans la section Dépannage
2. Notez le message d'erreur complet
3. Notez votre système d'exploitation et version de Python
4. Créez une issue sur GitHub (si applicable)

---

**Fait avec ❤️ pour vous aider à mieux organiser vos emails**
