# 📧 Guide d'Installation - Exportateur de Libellés Gmail

## 🎯 Objectif
Ce script récupère tous vos libellés Gmail et les exporte dans 3 formats :
- **TXT** : Liste formatée et lisible
- **CSV** : Pour Excel/Google Sheets
- **JSON** : Données brutes complètes

---

## ⚙️ Étape 1 : Installation des dépendances Python

python3 -m venv env
python3 -m venv menv
.PS C:\DATAS\AI\Projets\Perso\Worflows-Orga> python -m venv env
PS C:\DATAS\AI\Projets\Perso\Worflows-Orga> .\env\Scripts\activate 

### Sur Windows :
```bash
pip install --upgrade google-api-python-client google-auth-httplib2 google-auth-oauthlib
python.exe -m pip install --upgrade pip
```

### Sur Mac/Linux :
```bash
pip3 install --upgrade google-api-python-client google-auth-httplib2 google-auth-oauthlib
```

---

## 🔑 Étape 2 : Obtenir les credentials Google (IMPORTANT!)

### 2.1 - Créer un projet Google Cloud

1. Allez sur : https://console.cloud.google.com/
2. Cliquez sur **"Sélectionner un projet"** en haut
3. Cliquez sur **"Nouveau projet"**
4. Nommez-le : `Gmail Labels Exporter`
5. Cliquez sur **"Créer"**

### 2.2 - Activer l'API Gmail

1. Dans le menu de gauche, allez dans : **"API et services" > "Bibliothèque"**
2. Recherchez : `Gmail API`
3. Cliquez sur **Gmail API**
4. Cliquez sur **"Activer"**

### 2.3 - Créer les identifiants OAuth

1. Dans le menu de gauche : **"API et services" > "Identifiants"**
2. Cliquez sur **"+ CRÉER DES IDENTIFIANTS"**
3. Choisissez : **"ID client OAuth"**
4. Si demandé, configurez l'écran de consentement :
   - Type d'application : **Externe**
   - Nom de l'application : `Gmail Labels Exporter`
   - Email assistance utilisateur : votre email
   - Cliquez sur **"Enregistrer et continuer"**
   - Portées : Cliquez sur **"Enregistrer et continuer"** (pas besoin d'ajouter de portées)
   - Utilisateurs test : Ajoutez votre adresse Gmail
   - Cliquez sur **"Enregistrer et continuer"**

5. Revenez à **"Identifiants"** > **"+ CRÉER DES IDENTIFIANTS"** > **"ID client OAuth"**
6. Type d'application : **"Application de bureau"**
7. Nom : `Gmail Exporter Desktop`
8. Cliquez sur **"Créer"**

### 2.4 - Télécharger le fichier credentials

1. Une fenêtre apparaît avec vos identifiants
2. Cliquez sur **"TÉLÉCHARGER JSON"**
3. **Renommez** le fichier téléchargé en : `credentials.json`
4. **Placez** ce fichier dans le même dossier que `gmail_labels_exporter.py`

---

## 🚀 Étape 3 : Lancer le script

### Sur Windows :
```bash
python gmail_labels_exporter.py
```

### Sur Mac/Linux :
```bash
python3 gmail_labels_exporter.py
```

---

## 🔐 Étape 4 : Autorisation

1. Une page web s'ouvrira automatiquement
2. Connectez-vous à votre compte Gmail
3. Google affichera un avertissement : **"Application non vérifiée"**
   - Cliquez sur **"Paramètres avancés"**
   - Cliquez sur **"Accéder à Gmail Exporter Desktop (non sécurisé)"**
4. Autorisez l'accès en lecture seule à vos libellés
5. La fenêtre se fermera automatiquement
6. Le script commencera l'export !

---

## 📂 Fichiers générés

Après exécution, vous aurez 3 fichiers :

### 📄 gmail_labels.txt
```
================================================================================
LISTE COMPLÈTE DES LIBELLÉS GMAIL
Exporté le: 14/12/2024 15:30:00
Total: 823 libellés
================================================================================

📌 LIBELLÉS SYSTÈME (15)
--------------------------------------------------------------------------------
  • INBOX
  • SENT
  • TRASH
  ...

🏷️  LIBELLÉS PERSONNALISÉS (808)
--------------------------------------------------------------------------------
  • Ai_Outid
  • Ai_Outid/Formation
  • Ai_Outid/KDP
  ...
```

### 📊 gmail_labels.csv
Ouvrable dans Excel avec colonnes :
- ID du libellé
- Nom
- Type (system/user)
- Nombre de messages
- Messages non lus

### 🗂️ gmail_labels.json
Données brutes complètes au format JSON

---

## 🌳 Visualisation de la hiérarchie

Le script affiche aussi une arborescence de vos libellés :

```
🌳 HIÉRARCHIE DES LIBELLÉS
================================================================================

├── Ai_Outid
│   ├── ENTREPRISE
│   │   └── freelance
│   ├── Formation
│   ├── KDP
│   │   └── OUTILS KDP
│   └── TOOLS
│       ├── Images
│       ├── Musique
│       └── Videos
├── FUTURING_LAB
│   ├── DEV
│   ├── PORTAIL
│   └── PROTOTYPAGE
...
```

---

## ⚠️ Dépannage

### Erreur : "credentials.json introuvable"
→ Vérifiez que le fichier `credentials.json` est dans le même dossier que le script

### Erreur : "Module google not found"
→ Réinstallez les dépendances :
```bash
pip install --upgrade google-api-python-client google-auth-httplib2 google-auth-oauthlib
```

### Erreur : "Access denied"
→ Vérifiez que vous avez bien ajouté votre email dans les "Utilisateurs test" de Google Cloud Console

### Le navigateur ne s'ouvre pas
→ Copiez l'URL affichée dans le terminal et ouvrez-la manuellement dans votre navigateur

---

## 🔒 Sécurité

- Le script a accès **en lecture seule** à vos libellés
- Il **ne peut pas** lire le contenu de vos emails
- Il **ne peut pas** modifier ou supprimer vos libellés
- Le fichier `token.pickle` stocke votre authentification localement
- Gardez `credentials.json` et `token.pickle` **privés** !

---

## 🎯 Prochaines étapes

Une fois vos libellés exportés, je pourrai :
1. Analyser votre structure actuelle
2. Créer un plan de réorganisation
3. Générer un script de migration automatique
4. Créer des filtres Gmail pour automatiser le tri

---

## 📞 Besoin d'aide ?

Si vous rencontrez un problème, partagez-moi :
- Le message d'erreur complet
- L'étape où vous êtes bloqué
- Une capture d'écran si possible

Je vous aiderai à résoudre le problème ! 🚀
