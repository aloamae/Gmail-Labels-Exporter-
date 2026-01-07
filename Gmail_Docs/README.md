# 📧 Gmail Labels Exporter

Script Python pour exporter tous vos libellés Gmail en 3 formats différents.

## 🎯 Fonctionnalités

- ✅ Export en **TXT** (liste formatée)
- ✅ Export en **CSV** (pour Excel/Sheets)
- ✅ Export en **JSON** (données brutes)
- ✅ Affichage de la **hiérarchie** des libellés
- ✅ **Statistiques** complètes
- ✅ Accès **lecture seule** (100% sécurisé)

## 🚀 Démarrage rapide

### Windows
1. Double-cliquez sur `run_windows.bat`
2. Suivez les instructions à l'écran

### Mac/Linux
1. Ouvrez un terminal dans ce dossier
2. Exécutez : `chmod +x run_unix.sh && ./run_unix.sh`
3. Suivez les instructions à l'écran

## 📋 Installation manuelle

### 1. Installer les dépendances
```bash
# Windows
pip install -r requirements.txt

# Mac/Linux
pip3 install -r requirements.txt
```

### 2. Configurer Google Cloud (IMPORTANT!)

**Lisez attentivement le fichier `INSTRUCTIONS.md` pour :**
- Créer un projet Google Cloud
- Activer l'API Gmail
- Télécharger le fichier `credentials.json`

⚠️ **Sans le fichier `credentials.json`, le script ne fonctionnera pas !**

### 3. Lancer le script
```bash
# Windows
python gmail_labels_exporter.py

# Mac/Linux
python3 gmail_labels_exporter.py
```

## 📂 Structure des fichiers

```
gmail-labels-exporter/
├── gmail_labels_exporter.py    # Script principal
├── requirements.txt             # Dépendances Python
├── credentials.json            # ⚠️ À télécharger depuis Google Cloud
├── INSTRUCTIONS.md             # Guide détaillé d'installation
├── README.md                   # Ce fichier
├── run_windows.bat             # Lanceur Windows
└── run_unix.sh                 # Lanceur Mac/Linux
```

## 📊 Fichiers générés

Après exécution, vous obtiendrez :

### 📄 gmail_labels.txt
```
================================================================================
LISTE COMPLÈTE DES LIBELLÉS GMAIL
Exporté le: 14/12/2024 15:30:00
Total: 823 libellés
================================================================================

📌 LIBELLÉS SYSTÈME (15)
  • INBOX
  • SENT
  • TRASH
  ...

🏷️ LIBELLÉS PERSONNALISÉS (808)
  • Ai_Outid
  • Ai_Outid/Formation
  ...
```

### 📊 gmail_labels.csv
Tableau avec colonnes :
- ID du libellé
- Nom
- Type (system/user)
- Nombre de messages total
- Messages non lus

### 🗂️ gmail_labels.json
Données complètes au format JSON

### 🌳 Hiérarchie (dans le terminal)
```
🌳 HIÉRARCHIE DES LIBELLÉS
├── Ai_Outid
│   ├── Formation
│   ├── KDP
│   └── TOOLS
├── FUTURING_LAB
│   ├── DEV
│   └── PORTAIL
...
```

## 🔒 Sécurité

- ✅ Accès **lecture seule** uniquement
- ✅ Ne peut **pas lire** le contenu des emails
- ✅ Ne peut **pas modifier** ou supprimer les libellés
- ✅ Authentification **OAuth 2.0** sécurisée
- ⚠️ Gardez `credentials.json` et `token.pickle` **privés**

## ⚙️ Configuration avancée

### Portées OAuth modifiables
Dans le script, ligne 18 :
```python
SCOPES = ['https://www.googleapis.com/auth/gmail.readonly']
```

### Formats d'export personnalisables
Modifiez les fonctions :
- `export_to_txt()` : Format texte
- `export_to_csv()` : Format CSV
- `export_to_json()` : Format JSON

## 🐛 Dépannage

### "credentials.json introuvable"
→ Suivez le guide dans `INSTRUCTIONS.md` section 2

### "Module google not found"
→ Installez les dépendances : `pip install -r requirements.txt`

### "Access denied"
→ Ajoutez votre email dans "Utilisateurs test" sur Google Cloud Console

### Le navigateur ne s'ouvre pas
→ Copiez l'URL du terminal et ouvrez-la manuellement

## 📖 Documentation complète

**Lisez `INSTRUCTIONS.md` pour un guide pas-à-pas détaillé avec captures d'écran**

## 🎯 Prochaines étapes

Une fois vos libellés exportés :
1. Analysez votre structure actuelle
2. Planifiez une réorganisation
3. Créez un script de migration
4. Configurez des filtres automatiques

## 💡 Besoin d'aide ?

Si vous rencontrez un problème :
1. Consultez `INSTRUCTIONS.md`
2. Vérifiez la section **Dépannage** ci-dessus
3. Partagez le message d'erreur complet

## 📜 Licence

Script créé pour usage personnel. Libre d'utilisation et de modification.

---

**Fait avec ❤️ par Claude**
