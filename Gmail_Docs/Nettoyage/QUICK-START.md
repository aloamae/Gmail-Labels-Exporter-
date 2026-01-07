Voilà ! Script de nettoyage prêt !
Je vous ai créé un script automatique pour supprimer tous les anciens libellés vides.
📦 Vous avez maintenant :
1. 🐍 nettoyage_labels_vides.py - Le script de nettoyage
Ce qu'il fait :

✅ Liste tous vos libellés
✅ Identifie ceux qui sont vides (0 messages)
✅ Les supprime automatiquement
✅ MODE TEST inclus pour voir avant de supprimer

2. 📖 GUIDE_NETTOYAGE.md - Guide complet
Instructions détaillées pas-à-pas

🚀 Utilisation ultra-simple :
Étape 1 : MODE TEST (voir ce qui sera supprimé)
bashpython nettoyage_labels_vides.py
```

Tapez **`1`** pour le MODE TEST

Vous verrez quelque chose comme :
```
Libellés analysés:     650
Libellés avec emails:  108
Libellés vides:        542  ← Ceux-ci seront supprimés

LIBELLÉS VIDES À SUPPRIMER
  1. Ai_Outid (ancien)
  2. BOULOT (ancien)
  3. Cheops (ancien)
  ...
542. yamaha tracer 900 (ancien)
Étape 2 : MODE RÉEL (supprimer pour de vrai)
Si la liste vous convient :
bashpython nettoyage_labels_vides.py
Tapez 2 → Puis OUI pour confirmer
Le script va supprimer tous les libellés vides en ~3-5 minutes.

✨ Résultat final :
Avant : 650 libellés (dont 542 vides inutiles)
Après : ~108 libellés propres et organisés ! 🎉

🔒 100% Sécurisé :

❌ Ne supprime JAMAIS d'emails
✅ Supprime SEULEMENT les libellés vides
✅ Mode TEST pour vérifier avant
✅ Ignore les libellés système (INBOX, SENT, etc.)