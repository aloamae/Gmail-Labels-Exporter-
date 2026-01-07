# Gmail Labels Exporter & Claude Toolkit

Boîte à outils Python complète pour exporter et analyser tous vos libellés Gmail, avec intégration simple de l'assistant Claude.

## Fonctionnalités

- ✅ **Export complet des libellés Gmail** en TXT, CSV et JSON
- ✅ **Hiérarchie et statistiques** détaillées de vos libellés
- ✅ **Séparation système/personnalisés** pour une analyse claire
- ✅ **Scripts de lancement interactifs** pour Windows, macOS et Linux
- ✅ **API Python réutilisable** pour vos propres projets
- ✅ **Intégration Claude** pour analyser et réorganiser vos libellés
- ✅ **Accès Gmail sécurisé** en lecture seule via OAuth 2.0
- ✅ **Documentation complète** et exemples d'utilisation

## Démarrage rapide

### Windows

1. Téléchargez le projet
2. Configurez Google Cloud (voir [INSTRUCTIONS.md](INSTRUCTIONS.md))
3. Placez `credentials.json` à la racine
4. Double-cliquez sur `run_windows.bat`

### macOS / Linux

```bash
# Cloner ou télécharger le projet
git clone https://github.com/votre-username/gmail-labels-exporter-clj.git
cd gmail-labels-exporter-clj

# Configurer Google Cloud (voir INSTRUCTIONS.md)
# Placer credentials.json à la racine

# Lancer le script
chmod +x run_unix.sh
./run_unix.sh
```

### Installation manuelle

```bash
# Installer les dépendances
pip install -r requirements.txt

# Lancer l'export
python Scripts/gmail_labels_exporter.py
```

## Configuration Google Cloud

**IMPORTANT**: Vous devez configurer Google Cloud avant la première utilisation.

Suivez le guide détaillé dans [INSTRUCTIONS.md](INSTRUCTIONS.md) pour:

1. Créer un projet Google Cloud
2. Activer l'API Gmail
3. Créer des identifiants OAuth 2.0
4. Télécharger `credentials.json`

## Formats de sortie

### 📄 gmail_labels.txt

Liste formatée et lisible avec hiérarchie:

```
================================================================================
LISTE COMPLÈTE DES LIBELLÉS GMAIL
Exporté le: 07/01/2025 17:45:00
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
  • Ai_Outid/KDP
  ...
```

### 📊 gmail_labels.csv

Tableau pour Excel/Google Sheets:

| ID | Nom | Type | Messages Total | Messages Non Lus |
|----|-----|------|---------------|-----------------|
| Label_123 | Ai_Outid | user | 1245 | 42 |
| Label_456 | Inbox | system | 3421 | 156 |

### 🗂️ gmail_labels.json

Données brutes pour traitement programmatique:

```json
[
  {
    "id": "Label_123",
    "name": "Ai_Outid",
    "type": "user",
    "messagesTotal": 1245,
    "messagesUnread": 42
  }
]
```

## Exemples d'utilisation

### Utiliser l'API Python

```python
from gmail_labels_exporter import get_gmail_service, get_all_labels, export_to_json

# Connexion à Gmail
service = get_gmail_service()

# Récupérer tous les libellés
labels = get_all_labels(service)

# Export personnalisé
custom_labels = [l for l in labels if l['type'] == 'user']
export_to_json(custom_labels, 'outputs/custom_only.json')
```

### Intégration avec Claude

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

```bash
# Exemple d'utilisation basique
python Scripts/example_usage.py

# Exemple d'intégration Claude
python Scripts/example_claude_integration.py
```

## Structure du projet

```
gmail-labels-exporter-clj/
├── README.md                          # Ce fichier
├── INSTRUCTIONS.md                    # Guide d'installation détaillé
├── CLAUDE.md                          # Documentation intégration Claude
├── LICENSE                            # Licence MIT
├── requirements.txt                   # Dépendances Python
├── .gitignore                         # Fichiers à ignorer
│
├── run_windows.bat                    # Lanceur Windows
├── run_unix.sh                        # Lanceur macOS/Linux
│
├── Scripts/
│   ├── gmail_labels_exporter.py      # Script principal d'export
│   ├── claude_helper.py              # Module intégration Claude
│   ├── example_usage.py              # Exemples d'utilisation
│   └── example_claude_integration.py # Exemples Claude
│
└── outputs/                           # Dossier de sortie (créé automatiquement)
    ├── gmail_labels.txt
    ├── gmail_labels.csv
    └── gmail_labels.json
```

## Cas d'usage

### 1. Audit de vos libellés

Identifiez les libellés:
- En double ou redondants
- Mal organisés ou mal nommés
- Inutilisés ou obsolètes

### 2. Planification de réorganisation

Exportez vos libellés et utilisez Claude pour:
- Suggérer une meilleure hiérarchie
- Proposer des fusions de libellés
- Recommander des suppressions

### 3. Création de filtres automatiques

Analysez vos libellés avec Claude pour:
- Identifier des patterns dans vos emails
- Suggérer des filtres Gmail pertinents
- Automatiser votre organisation

### 4. Migration ou sauvegarde

- Sauvegardez la structure de vos libellés
- Documentez votre organisation actuelle
- Préparez une migration vers un autre compte

### 5. Analyse statistique

- Identifiez vos libellés les plus utilisés
- Mesurez votre taux de lecture
- Trouvez les emails non traités

## Sécurité et confidentialité

- ✅ **Lecture seule**: Le script ne peut QUE lire les libellés
- ✅ **Aucun accès aux emails**: Ne lit PAS le contenu de vos messages
- ✅ **Aucune modification**: Ne peut PAS créer/modifier/supprimer des libellés
- ✅ **Authentification OAuth 2.0** sécurisée
- ✅ **Stockage local**: Toutes les données restent sur votre ordinateur
- ⚠️ Gardez `credentials.json` et `token.pickle` privés

## Dépannage

### "credentials.json introuvable"

Consultez [INSTRUCTIONS.md](INSTRUCTIONS.md) section Configuration Google Cloud

### "Module google not found"

```bash
pip install -r requirements.txt
```

### "Access denied"

1. Ajoutez votre email dans "Utilisateurs test" sur Google Cloud Console
2. Supprimez `token.pickle` et réessayez

### Plus d'aide

Consultez la section complète [Dépannage dans INSTRUCTIONS.md](INSTRUCTIONS.md#dépannage)

## Documentation complète

- **[INSTRUCTIONS.md](INSTRUCTIONS.md)** - Guide d'installation pas-à-pas
- **[CLAUDE.md](CLAUDE.md)** - Documentation d'intégration Claude
- **[Scripts/claude_helper.py](Scripts/claude_helper.py)** - Module Python documenté
- **[Scripts/example_usage.py](Scripts/example_usage.py)** - Exemples d'utilisation
- **[Scripts/example_claude_integration.py](Scripts/example_claude_integration.py)** - Exemples Claude

## Technologie

- **Python 3.7+** - Langage principal
- **Google Gmail API** - Accès aux libellés Gmail
- **OAuth 2.0** - Authentification sécurisée
- **Cross-platform** - Windows, macOS, Linux

## Dépendances

```
google-api-python-client==2.108.0
google-auth-httplib2==0.2.0
google-auth-oauthlib==1.2.0
```

## Contribution

Les contributions sont les bienvenues! N'hésitez pas à:

1. Fork le projet
2. Créer une branche feature (`git checkout -b feature/AmazingFeature`)
3. Commit vos changements (`git commit -m 'Add AmazingFeature'`)
4. Push vers la branche (`git push origin feature/AmazingFeature`)
5. Ouvrir une Pull Request

## Licence

Distribué sous licence MIT. Voir [LICENSE](LICENSE) pour plus d'informations.

## Support

- 📖 Consultez [INSTRUCTIONS.md](INSTRUCTIONS.md) pour un guide détaillé
- 🤖 Consultez [CLAUDE.md](CLAUDE.md) pour l'intégration IA
- 🐛 Signalez des bugs via GitHub Issues
- 💬 Posez des questions via GitHub Discussions

## Roadmap

- [ ] Interface graphique (GUI)
- [ ] Support multi-comptes Gmail
- [ ] Export vers d'autres formats (Excel, PDF)
- [ ] Intégration directe avec l'API Claude (Anthropic)
- [ ] Analyse de patterns avec Machine Learning
- [ ] Suggestions automatiques de filtres Gmail

---

**Fait avec ❤️ pour vous aider à mieux organiser vos emails**

⭐ Si ce projet vous est utile, n'hésitez pas à mettre une étoile sur GitHub!
