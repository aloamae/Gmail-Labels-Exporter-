# 🧹 GUIDE DE NETTOYAGE - Libellés Vides Gmail

## 📋 Vue d'ensemble

Ce script supprime automatiquement **tous les libellés vides** (0 messages) de votre Gmail.

**Pourquoi faire ça ?**
- Après la migration, beaucoup d'anciens libellés sont maintenant vides
- Gmail sera plus propre et plus rapide
- Navigation simplifiée dans la barre latérale

---

## 🚀 UTILISATION

### Étape 1: Lancer le script

```bash
# Windows
python nettoyage_labels_vides.py

# Mac/Linux
python3 nettoyage_labels_vides.py
```

### Étape 2: Choisir le mode

Vous verrez ce menu :

```
Modes disponibles:
  1. MODE TEST (dry-run) - Affiche quels libellés seraient supprimés
  2. MODE RÉEL - Supprime réellement les libellés vides
  3. ANNULER

Votre choix (1/2/3):
```

**Tapez `1` pour le MODE TEST** (recommandé la première fois)

---

## 📊 MODE TEST - Ce que vous verrez

```
================================================================================
NETTOYAGE DES LIBELLÉS VIDES (MODE TEST)
================================================================================

✅ Récupéré 650 libellés personnalisés
ℹ️  Analyse des libellés...

⚠️  [VIDE] Ai_Outid (0 messages)
⚠️  [VIDE] BOULOT (0 messages)
⚠️  [VIDE] Cheops (0 messages)
⚠️  [VIDE] Formation (0 messages)
...

================================================================================
STATISTIQUES
================================================================================
Libellés analysés:     650
Libellés avec emails:  108
Libellés vides:        542

================================================================================
LIBELLÉS VIDES À SUPPRIMER
================================================================================
  1. Ai_Outid
  2. BOULOT
  3. Cheops
  ...
542. yamaha tracer 900

ℹ️  [MODE TEST] 542 libellés seraient supprimés
```

**Vérifiez cette liste !** Assurez-vous que ce sont bien les anciens libellés à supprimer.

---

## ⚡ MODE RÉEL - Suppression effective

Si le test vous convient :

1. **Relancez le script**
2. **Tapez `2`** pour le MODE RÉEL
3. **Tapez `OUI`** pour confirmer

Le script va alors :
```
================================================================================
SUPPRESSION EN COURS
================================================================================

[1/542] ✅ Supprimé: Ai_Outid
[2/542] ✅ Supprimé: BOULOT
[3/542] ✅ Supprimé: Cheops
...
[542/542] ✅ Supprimé: yamaha tracer 900

================================================================================
RÉSUMÉ
================================================================================
Libellés supprimés avec succès: 542
Échecs:                         0

🎉 542 libellés vides ont été supprimés !
```

---

## ⏱️ Temps estimé

- **MODE TEST**: 30 secondes - 1 minute
- **MODE RÉEL**: 3-5 minutes (selon le nombre de libellés)

Le script fait des pauses automatiques pour éviter les limitations de l'API Gmail.

---

## 🔍 Que supprime exactement le script ?

Le script supprime **UNIQUEMENT** :
- ✅ Les libellés personnalisés (créés par vous)
- ✅ Qui ont **0 messages** (totalement vides)

Le script **NE supprime PAS** :
- ❌ Les libellés système (INBOX, SENT, TRASH, etc.)
- ❌ Les libellés qui ont encore des messages
- ❌ Vos emails (jamais !)

---

## 🛡️ Sécurité

- Le script ne peut **jamais supprimer d'emails**
- Il a **seulement** accès à la gestion des libellés
- Le MODE TEST vous montre **exactement** ce qui sera fait
- Vous devez confirmer avec **"OUI"** en majuscules

---

## 💡 Conseils

### Avant de lancer en MODE RÉEL :

1. ✅ **Vérifiez la liste** des libellés vides en MODE TEST
2. ✅ **Rechargez Gmail** (F5) pour être sûr que tout est à jour
3. ✅ **Vérifiez** que la migration s'est bien passée

### Si vous avez un doute :

- Gardez un libellé vide ? → Créez-le manuellement après (c'est rapide)
- Pas sûr ? → Relancez juste le MODE TEST pour voir

---

## ❓ FAQ

### Le script a supprimé trop de libellés !
→ Impossible ! Le script supprime **seulement** les libellés avec 0 messages
→ Si un libellé avait ne serait-ce qu'1 message, il est conservé

### J'ai fermé le script en pleine suppression
→ Pas de panique ! Relancez-le, il continuera de supprimer les libellés vides restants

### Combien de temps ça prend ?
→ Environ 3-5 minutes pour ~500 libellés vides
→ Le script fait des pauses pour éviter les limitations de Gmail

### Puis-je annuler une suppression ?
→ Non, une fois supprimés, les libellés vides sont définitivement effacés
→ Mais ce sont des libellés **vides**, donc aucune perte d'emails

### Et si je veux garder certains libellés vides ?
→ Ajoutez-y un email temporaire avant de lancer le script
→ Ou recréez-les manuellement après (très rapide)

---

## 🎯 Résultat attendu

### Avant le nettoyage :
```
Gmail - 650 libellés
├── AI_OUTID (vide - ancien)
├── Ai_Outid (vide - ancien)  
├── AI_OUTID/FORMATION (15 messages) ✅
├── BOULOT (vide - ancien)
├── PRO (vide - ancien)
├── PRO/ENTREPRISES/Cheops (3 messages) ✅
...
```

### Après le nettoyage :
```
Gmail - 108 libellés (PROPRE!)
├── AI_OUTID/FORMATION (15 messages) ✅
├── PRO/ENTREPRISES/Cheops (3 messages) ✅
├── MUSIQUE/INSTRUMENTS/Basse (264 messages) ✅
...
```

**Seulement les libellés utiles restent !** 🎉

---

## ✅ Checklist

Avant de lancer en MODE RÉEL :

- [ ] J'ai lancé le MODE TEST
- [ ] J'ai vérifié la liste des libellés vides
- [ ] Je confirme que ce sont les anciens libellés à supprimer
- [ ] J'ai rechargé Gmail pour être sûr
- [ ] Je suis prêt à taper "OUI" pour confirmer

**Tout est OK ? Lancez le nettoyage !** 🧹

---

**Fait avec ❤️ pour un Gmail propre et organisé**
