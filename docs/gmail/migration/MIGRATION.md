# 🚀 GUIDE D'UTILISATION - Migration des Libellés Gmail

## 📋 Vue d'ensemble

Ce guide vous accompagne dans la migration complète de vos 650 libellés Gmail vers une structure optimisée de ~100 libellés.

**Résultats attendus:**
- ✅ Réduction de 650 → ~100 libellés
- ✅ Structure hiérarchique claire (2-3 niveaux max)
- ✅ Suppression de tous les doublons
- ✅ Aucun email perdu

---

## ⚠️ IMPORTANT - À LIRE AVANT DE COMMENCER

### Sauvegarde recommandée
Bien que le script soit sûr et testé, il est recommandé de:
1. Exporter vos emails avec Google Takeout (optionnel)
2. Utiliser d'abord le **MODE TEST** pour voir ce qui sera fait

### Temps estimé
- Mode TEST: ~5-10 minutes
- Migration réelle: ~30-60 minutes (selon le nombre d'emails)

### Prérequis
- Python 3.7+ installé
- Fichier `credentials.json` configuré (voir INSTRUCTIONS.md)
- Connexion Internet stable

---

## 📁 Fichiers nécessaires

Assurez-vous d'avoir ces fichiers dans le même dossier:

```
mon-dossier-migration/
├── credentials.json              # Configuration Google Cloud
├── migration_labels_gmail.py     # Script principal
├── mapping_complet.csv          # Table de correspondance
├── INSTRUCTIONS.md              # Guide installation API
└── token.pickle                 # Créé automatiquement au 1er lancement
```

---

## 🎯 ÉTAPE PAR ÉTAPE

### Étape 1: Installation des dépendances

```bash
# Windows
pip install --upgrade google-api-python-client google-auth-httplib2 google-auth-oauthlib

# Mac/Linux
pip3 install --upgrade google-api-python-client google-auth-httplib2 google-auth-oauthlib
```

### Étape 2: Configuration de l'API Gmail

**SI vous n'avez pas encore le fichier `credentials.json`:**

1. Suivez le guide complet dans `INSTRUCTIONS.md`
2. Placez le fichier `credentials.json` téléchargé dans le dossier

**SI vous avez déjà exporté vos libellés:**

Vous avez déjà configuré l'API! Le fichier `credentials.json` et `token.pickle` sont prêts.

### Étape 3: Lancer le MODE TEST (RECOMMANDÉ)

⚠️ **Toujours commencer par le mode TEST!**

```bash
# Windows
python migration_labels_gmail.py

# Mac/Linux
python3 migration_labels_gmail.py
```

**Ce qui va se passer:**

1. Une page web s'ouvrira pour l'authentification
2. Autorisez l'accès à votre compte Gmail
3. Le script affichera le menu:

```
Mode disponibles:
  1. MODE TEST (dry-run) - Affiche ce qui serait fait sans rien modifier
  2. MODE RÉEL - Effectue réellement la migration
  3. ANNULER

Votre choix (1/2/3):
```

4. **Tapez `1` pour le MODE TEST**

### Étape 4: Analyser les résultats du TEST

Le script affichera:

```
================================================================================
ÉTAPE 1: Création des nouveaux libellés
================================================================================

[TEST] Créerait: AI_OUTID
[TEST] Créerait: AI_OUTID/FORMATION
[TEST] Créerait: AI_OUTID/PROJETS/Figma
...

✅ Nouveaux libellés: 95

================================================================================
ÉTAPE 2: Migration des emails
================================================================================

[TEST] Supprimerait: ASUPPRIMER
ℹ️  Migration 45 messages: Ai_Outid/Formation → AI_OUTID/FORMATION
[TEST] Migrerait 45 messages
...

================================================================================
STATISTIQUES DE MIGRATION
================================================================================
Libellés créés:     95
Messages migrés:    15247
Libellés supprimés: 125
Libellés ignorés:   32
Erreurs:            0
```

**Vérifications importantes:**
- ✅ Le nombre de libellés créés (~95-100)
- ✅ Le nombre de messages à migrer
- ✅ Pas d'erreurs critiques
- ✅ Les libellés ignorés sont normaux (libellés déjà supprimés manuellement)

### Étape 5: Exécuter la MIGRATION RÉELLE

**⚠️ ATTENTION: Cette étape modifie réellement vos libellés!**

Si le mode TEST vous convient:

1. Relancez le script:
```bash
python migration_labels_gmail.py
```

2. Tapez `2` pour le MODE RÉEL

3. Confirmation demandée:
```
⚠️  Êtes-vous ABSOLUMENT SÛR? Tapez 'OUI' pour confirmer:
```

4. **Tapez exactement `OUI` (en majuscules)**

5. La migration démarre!

### Étape 6: Patienter pendant la migration

**Ce qui se passe:**

```
================================================================================
ÉTAPE 1: Création des nouveaux libellés
================================================================================

✅ Créé: AI_OUTID
✅ Créé: AI_OUTID/FORMATION
✅ Créé: AI_OUTID/PROJETS/Figma
...

================================================================================
ÉTAPE 2: Migration des emails
================================================================================

ℹ️  Migration 45 messages: Ai_Outid/Formation → AI_OUTID/FORMATION
ℹ️  Progression: 100/45
✅ Nettoyé: Ai_Outid/Formation
...
```

**Temps estimé:** 30-60 minutes selon le volume

**⚠️ NE FERMEZ PAS LA FENÊTRE pendant la migration!**

### Étape 7: Vérifier les résultats

Une fois terminé:

```
================================================================================
STATISTIQUES DE MIGRATION
================================================================================
Libellés créés:     95
Messages migrés:    15247
Libellés supprimés: 555
Libellés ignorés:   32
Erreurs:            0

🎉 Migration terminée!
```

**Dans Gmail:**
1. Rechargez la page Gmail (F5)
2. Vérifiez la barre latérale gauche
3. Vous devriez voir la nouvelle structure:

```
├── AI_OUTID
│   ├── ENTREPRISE
│   ├── FORMATION
│   └── PROJETS
├── PRO
│   ├── ENTREPRISES
│   ├── FUTURING_LAB
│   └── FORMATIONS
├── MUSIQUE
│   ├── GROUPES
│   ├── INSTRUMENTS
│   └── STUDIO
...
```

---

## 🔍 QUE FAIT EXACTEMENT LE SCRIPT?

### Phase 1: Création (5-10 min)
1. Lit le fichier `mapping_complet.csv`
2. Crée tous les nouveaux libellés dans Gmail
3. Respecte la hiérarchie (parents créés avant enfants)

### Phase 2: Migration (20-50 min)
Pour chaque ancien libellé:

**Action DEPLACER/RENOMMER:**
1. Récupère tous les messages avec l'ancien libellé
2. Ajoute le nouveau libellé à ces messages
3. Retire l'ancien libellé
4. Supprime l'ancien libellé vide

**Action FUSIONNER:**
1. Récupère les messages de l'ancien libellé
2. Ajoute le nouveau libellé
3. Retire l'ancien libellé
4. Supprime l'ancien libellé

**Action SUPPRIMER:**
1. Supprime directement le libellé
2. Les emails restent dans la boîte de réception

---

## ❓ FAQ & DÉPANNAGE

### Le script est bloqué sur "Connexion à Gmail..."
→ Vérifiez que `credentials.json` est dans le bon dossier
→ Supprimez `token.pickle` et relancez

### Erreur: "Label name exists"
→ Normal! Le script détecte automatiquement et utilise le libellé existant

### J'ai fermé le script en pleine migration!
→ Pas de panique! Relancez le script
→ Les libellés déjà créés seront réutilisés
→ Les messages déjà migrés ne seront pas re-migrés

### Combien de temps ça prend?
→ Mode TEST: 5-10 minutes
→ Migration réelle: 30-60 minutes pour 15000+ emails

### Puis-je utiliser Gmail pendant la migration?
→ OUI! Vous pouvez continuer à utiliser Gmail normalement
→ Évitez juste de modifier les libellés en cours de migration

### Et si je veux annuler?
→ Fermez le script (CTRL+C)
→ Les modifications déjà faites resteront
→ Vous pourrez reprendre plus tard

### Erreur: "Rate limit exceeded"
→ Le script inclut des pauses automatiques
→ Si ça arrive quand même: attendez 1 minute et relancez

---

## 📊 PERSONNALISATION

### Modifier le mapping

Si vous voulez changer certaines destinations:

1. Ouvrez `mapping_complet.csv` dans Excel/LibreOffice
2. Modifiez la colonne `Nouveau_Label`
3. Sauvegardez le CSV (format UTF-8)
4. Relancez le script

### Exclure certaines migrations

Dans `mapping_complet.csv`, changez l'`Action` en `CONSERVER` pour garder un libellé tel quel.

---

## 🎯 APRÈS LA MIGRATION

### 1. Vérification visuelle
- Parcourez vos nouveaux libellés dans Gmail
- Vérifiez que les emails sont au bon endroit
- Testez la recherche avec les nouveaux libellés

### 2. Créer des filtres automatiques
Le script peut aussi générer des filtres Gmail pour automatiser le tri futur.
(Voir le fichier `creation_filtres_gmail.md`)

### 3. Nettoyage final
Supprimez manuellement les quelques libellés système obsolètes si nécessaire.

---

## 🆘 SUPPORT

Si vous rencontrez un problème:

1. **Consultez d'abord la section FAQ ci-dessus**
2. **Vérifiez les logs du script** (messages d'erreur)
3. **Relancez en mode TEST** pour diagnostiquer
4. **Partagez le message d'erreur complet** si vous avez besoin d'aide

---

## ✅ CHECKLIST FINALE

Avant de lancer la migration réelle:

- [ ] J'ai installé les dépendances Python
- [ ] J'ai le fichier `credentials.json` configuré
- [ ] J'ai lancé le MODE TEST avec succès
- [ ] J'ai vérifié les statistiques du test
- [ ] Je suis prêt pour la migration réelle
- [ ] J'ai ~1 heure devant moi sans interruption
- [ ] Ma connexion Internet est stable

**Tout est OK? Lancez la migration! 🚀**

---

**Fait avec ❤️ pour optimiser votre Gmail**
