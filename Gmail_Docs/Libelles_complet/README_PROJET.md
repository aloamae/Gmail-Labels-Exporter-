# 📧 Projet de Classification Gmail Optimisée

> Système de classification hiérarchique pour Gmail - De 650 à 108 libellés organisés

## 🎯 Objectif du projet

Ce projet vise à créer un système de classification email efficace et maintenable pour Gmail, en réduisant drastiquement le nombre de libellés tout en améliorant l'organisation et la recherche.

### Résultats obtenus

- **Réduction** : 650 → 108 libellés (-84%)
- **Structure** : Hiérarchique sur 2-3 niveaux
- **Clarté** : 13 catégories principales
- **Efficacité** : Recherche facilitée par préfixes logiques

---

## 📚 Documentation

### Fichiers principaux

1. **DOCUMENTATION_LABELS_COMPLETE.md**
   - Liste exhaustive des 108 libellés
   - Description détaillée de chaque catégorie
   - Exemples de mots-clés pour chaque libellé
   - Guide d'utilisation

2. **mapping_complet.csv**
   - Correspondance ancien → nouveau libellé (760 lignes)
   - Actions à effectuer (DEPLACER, FUSIONNER, SUPPRIMER)
   - Notes explicatives

3. **analyse_labels_gmail.md**
   - Analyse de la structure originale (650 libellés)
   - Identification des problèmes (doublons, incohérences)
   - Statistiques détaillées

4. **plan_reorganisation.md**
   - Plan détaillé de la nouvelle structure
   - Justification des choix d'organisation

---

## 🗂️ Structure des 13 catégories principales

```
📧 Gmail (108 libellés organisés)
│
├── 🤖 AI_OUTID          (~25 libellés) - Intelligence Artificielle
├── 💼 PRO               (~30 libellés) - Professionnel
├── 🎵 MUSIQUE           (~15 libellés) - Activités musicales
├── 🏍️  VEHICULES        (~25 libellés) - Motos & Automobiles
├── 🏠 MAISON            (~20 libellés) - Habitat & Travaux
├── 💰 FINANCES          (~30 libellés) - Banques & Assurances
├── 👨‍👩‍👧‍👦 FAMILLE           (~20 libellés) - Cercle familial
├── 🏔️  LOISIRS          (~25 libellés) - Sports & Activités
├── ✈️  VOYAGES          (~15 libellés) - Déplacements
├── 💻 INFORMATIQUE      (~40 libellés) - Systèmes & Dev
├── 🛒 ACHATS            (~10 libellés) - E-commerce
├── 🎮 MULTIMEDIA        (~15 libellés) - Streaming & Gaming
└── 📚 ADMIN_DIVERS      (~20 libellés) - Administration
```

---

## 🛠️ Scripts et outils

### Scripts Python fournis

1. **gmail_labels_exporter.py**
   - Export de tous les libellés Gmail
   - Génère 3 fichiers : TXT, CSV, JSON
   - Affiche la hiérarchie des libellés

2. **migration_labels_gmail.py**
   - Migration automatique des libellés
   - Mode TEST (simulation) et MODE RÉEL
   - Gestion des erreurs et rate limiting
   - Statistiques en temps réel

3. **nettoyage_labels_vides.py**
   - Suppression automatique des libellés vides
   - Mode TEST pour prévisualisation
   - Nettoyage post-migration

### Guides d'utilisation

- **GUIDE_MIGRATION.md** : Guide complet de migration
- **GUIDE_NETTOYAGE.md** : Guide de nettoyage des libellés vides
- **INSTRUCTIONS.md** : Configuration de l'API Gmail

---

## 🚀 Démarrage rapide

### Prérequis

- Python 3.7+
- Compte Gmail
- Accès API Gmail (voir INSTRUCTIONS.md)

### Installation

```bash
# 1. Cloner ou télécharger le projet
git clone [repository-url]
cd gmail-classification

# 2. Installer les dépendances
pip install -r requirements.txt

# 3. Configurer l'API Gmail
# Suivre INSTRUCTIONS.md pour obtenir credentials.json
```

### Utilisation

```bash
# 1. Exporter vos libellés actuels
python gmail_labels_exporter.py

# 2. (Optionnel) Personnaliser le mapping
# Éditer mapping_complet.csv selon vos besoins

# 3. Tester la migration
python migration_labels_gmail.py
# Choisir option 1 (MODE TEST)

# 4. Lancer la migration
python migration_labels_gmail.py
# Choisir option 2 (MODE RÉEL)

# 5. Nettoyer les libellés vides
python nettoyage_labels_vides.py
```

---

## 📖 Principes de classification

### 1. Hiérarchie claire

```
CATEGORIE/
├── Sous-Categorie/
│   └── Detail
└── Autre-Sous-Categorie
```

**Règles :**
- Maximum 3 niveaux de profondeur
- Noms explicites et cohérents
- Pas d'accents ni caractères spéciaux

### 2. Regroupement logique

Les libellés sont organisés par **thématique**, pas par **source** :
- ❌ Ancien : "Cheops", "Cheops Mail", "Cheops TodoList"
- ✅ Nouveau : "PRO/ENTREPRISES/Cheops/Mail", "PRO/ENTREPRISES/Cheops/TodoList"

### 3. Élimination des doublons

- Fusion des libellés similaires
- Standardisation de la casse
- Suppression des libellés obsolètes

### 4. Évolutivité

- Structure extensible
- Facile d'ajouter de nouveaux libellés
- Maintenable dans le temps

---

## 🎓 Cas d'usage

### Recherche rapide

Grâce aux préfixes clairs :

```
Rechercher: "label:FINANCES"
→ Tous les emails financiers

Rechercher: "label:FINANCES/BANQUES/Boursorama"
→ Uniquement Boursorama

Rechercher: "label:VEHICULES/MOTOS"
→ Tous les emails motos
```

### Organisation projet

Pour un projet spécifique :

```
AI_OUTID/PROJETS/Langgraph_RAG/
├── Documentation
├── Code
├── Tests
└── Déploiement
```

### Automatisation

Créer des filtres Gmail basés sur la nouvelle structure :

```
Si: contient "invoice" ET de "stripe.com"
→ Appliquer libellé: FINANCES/BANQUES/Paypal
```

---

## 📊 Statistiques du projet

### Avant la réorganisation

| Métrique | Valeur |
|----------|--------|
| Libellés totaux | 650 |
| Doublons | ~50 |
| Libellés vides | ~400 |
| Niveaux hiérarchiques | 1-2 (rare) |
| Problèmes | Noms incohérents, majuscules aléatoires |

### Après la réorganisation

| Métrique | Valeur |
|----------|--------|
| Libellés actifs | 108 |
| Doublons | 0 |
| Libellés vides | 0 |
| Niveaux hiérarchiques | 2-3 (systématique) |
| Cohérence | Nommage uniforme |

---

## 🔄 Maintenance

### Revue trimestrielle

1. Exécuter `gmail_labels_exporter.py`
2. Vérifier les libellés avec peu d'emails
3. Fusionner si nécessaire
4. Supprimer les libellés vides

### Ajout de nouveaux libellés

**Avant de créer un nouveau libellé :**

1. ✅ Vérifier qu'un libellé existant ne convient pas
2. ✅ Respecter la hiérarchie (max 3 niveaux)
3. ✅ Utiliser la même convention de nommage
4. ✅ Documenter dans DOCUMENTATION_LABELS_COMPLETE.md

**Exemple :**
```
Besoin: Classifier les emails du nouveau projet "Chatbot"
Solution: AI_OUTID/PROJETS/Chatbot
```

---

## 🌟 Avantages du système

### Pour l'utilisateur

- ✅ **Navigation rapide** : Structure claire et logique
- ✅ **Recherche efficace** : Préfixes cohérents
- ✅ **Moins de clics** : Hiérarchie bien pensée
- ✅ **Vue d'ensemble** : Catégories principales visibles

### Pour la maintenance

- ✅ **Évolutif** : Facile d'ajouter des catégories
- ✅ **Maintenable** : Structure documentée
- ✅ **Automatisable** : Filtres Gmail simplifiés
- ✅ **Portable** : Peut s'adapter à d'autres comptes

---

## 🔗 Intégrations futures

### Prévues

1. **MindsDB** : Base de connaissances automatique
   - Classification automatique des emails
   - Suggestions de libellés par IA
   - Agent intelligent de tri

2. **Filtres automatiques**
   - Règles basées sur expéditeur
   - Règles basées sur mots-clés
   - Règles basées sur pièces jointes

3. **Dashboard Analytics**
   - Visualisation de la répartition des emails
   - Tendances temporelles
   - Alertes sur volumes anormaux

---

## 📝 Notes techniques

### Format de données

**CSV (mapping_complet.csv) :**
```csv
Ancien_Label,Nouveau_Label,Action,Notes
ACHAT MOTOS,VEHICULES/MOTOS/Achat_Vente,DEPLACER,
Formation,PRO/FORMATIONS,DEPLACER,
Ai_Outid,AI_OUTID,RENOMMER,Harmoniser casse
```

**JSON (gmail_labels.json) :**
```json
{
  "id": "Label_123",
  "name": "AI_OUTID/FORMATION",
  "type": "user",
  "messagesTotal": 45,
  "messagesUnread": 2
}
```

### API Gmail utilisée

- **Endpoint** : `gmail.users.labels`
- **Méthodes** : list, create, delete, update
- **Rate limiting** : Géré automatiquement (pauses de 0.2-0.5s)
- **Permissions** : `gmail.modify` + `gmail.labels`

---

## 🤝 Contribution

Ce projet est personnel mais les principes peuvent être réutilisés.

### Réutilisation

Si vous souhaitez adapter ce système :

1. Téléchargez les scripts
2. Exportez vos libellés actuels
3. Adaptez `mapping_complet.csv` à vos besoins
4. Testez avec le MODE TEST
5. Lancez la migration

---

## 📄 Licence

Usage personnel - Libre de droits pour adaptation

---

## 📧 Contact

Pour toute question sur le projet :
- Consultez d'abord la documentation complète
- Vérifiez les guides d'utilisation

---

## 🗓️ Historique des versions

### v1.0 - Décembre 2024
- ✅ Migration initiale : 650 → 108 libellés
- ✅ 13 catégories principales créées
- ✅ Documentation complète
- ✅ Scripts de migration et nettoyage
- ✅ Guides d'utilisation

### Prochaines versions prévues

- v1.1 : Intégration MindsDB
- v1.2 : Filtres automatiques
- v1.3 : Dashboard analytics

---

**Projet créé en :** Décembre 2024  
**Statut :** Production ✅  
**Maintenance :** Trimestrielle
