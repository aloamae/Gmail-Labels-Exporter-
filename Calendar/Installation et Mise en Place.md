C'est une excellente initiative \! Une bonne documentation est essentielle pour la maintenance et le partage.

Voici le **README** complet et le **Tutoriel de Mise en Place** pour votre système d'automatisation Google Apps Script, structuré pour une clarté maximale.

-----

# 🚀 README : Système d'Automatisation des Tâches Google Agenda (ARK)

## Table des Matières

1.  [🎯 Objectif du Projet](https://www.google.com/search?q=%23objectif-du-projet)
2.  [⚙️ Architecture Technique](https://www.google.com/search?q=%23architecture-technique)
3.  [📋 Prérequis](https://www.google.com/search?q=%23pr%C3%A9requis)
4.  [🛠️ Installation et Mise en Place](https://www.google.com/search?q=%23installation-et-mise-en-place)
5.  [🎨 Règles et Catégories](https://www.google.com/search?q=%23r%C3%A8gles-et-cat%C3%A9gories)

-----

## 🎯 Objectif du Projet

Ce projet Google Apps Script (GAS) vise à créer un **système de suivi et de priorisation automatique** basé sur votre Google Agenda principal. Il permet de transformer certains événements de votre calendrier en tâches structurées, d'appliquer des statuts automatiques (`À faire`, `En cours`, `Reporté`, `Fait`), et d'envoyer des rapports quotidiens et hebdomadaires (**Rapport ARK**) pour assurer que vous ne perdez jamais de vue vos priorités.

Le système est **100% sans intervention manuelle** une fois configuré.

## ⚙️ Architecture Technique

Le code est modularisé en cinq fichiers pour une meilleure maintenabilité :

| Fichier | Rôle | Classes Utilisées | Déclenchement |
| :--- | :--- | :--- | :--- |
| `Config.gs` | Centralisation des constantes (mots-clés, emails, heures des triggers, couleurs). | N/A | N/A |
| `Setup.gs` | Création de la feuille de calcul de stockage et des **Triggers Automatiques**. | `ScriptApp`, `SpreadsheetApp` | Manuelle (`setup()`) |
| `Utils.gs` | Fonctions génériques : gestion des dates/semaines, accès au Sheet, logique de calcul de statut (`computeStatus`) et d'insertion/mise à jour (`upsertTask`). | `SpreadsheetApp`, `Utilities` | Appelé par les fonctions principales |
| `ScanAndStore.gs` | **Moteur principal.** Lecture de l'Agenda, classification des événements (`Type`), application du statut (`Statut`) et mise à jour du Google Sheet. | `CalendarApp` | Automatique (Tous les jours à 17h00) |
| `Reporting.gs` | Génération du contenu HTML des emails et envoi des rapports. | `GmailApp` | Automatique (Tous les jours à 19h00 et Dimanche à 19h30) |

## 📋 Prérequis

  * Un compte **Google** personnel ou Workspace.
  * Accès à **Google Apps Script**, **Google Agenda**, **Gmail** et **Google Sheets**.
  * **Adresse email valide** (pour recevoir les rapports).

## 🛠️ Installation et Mise en Place (Tutoriel)

Suivez ces étapes dans l'ordre pour rendre le système opérationnel.

### Étape 1 : Création du Projet Apps Script

1.  Accédez à votre Google Drive.
2.  Créez un nouveau projet Apps Script : **Nouveau** \> **Plus** \> **Google Apps Script**.
3.  Renommez le projet (Ex: `Automatisation-Agenda-ARK`).

### Étape 2 : Modularisation et Copie du Code

Il est crucial de créer les fichiers exactement comme nommé pour que le code fonctionne.

1.  **Fichier 1 : `Config.gs`**

      * Renommez le fichier par défaut `Code.gs` en **`Config.gs`**.
      * Collez le contenu du script `Config.gs` fourni précédemment.
      * **⚠️ Action Obligatoire :** Modifiez la ligne `EMAIL_RECIPIENT` avec votre adresse email.

    <!-- end list -->

    ```javascript
    // Dans Config.gs
    EMAIL_RECIPIENT: 'votre.email@example.com', // **<-- MODIFIER ICI**
    ```

2.  **Fichier 2 à 5 : Création des modules**

      * Cliquez sur **+** (Ajouter un fichier) \> **Script**.
      * Créez successivement les fichiers :
          * **`Setup.gs`**
          * **`Utils.gs`**
          * **`ScanAndStore.gs`**
          * **`Reporting.gs`**
      * Collez le code correspondant dans chacun de ces nouveaux fichiers.

### Étape 3 : Exécution de la Fonction `setup()` et Autorisations

C'est l'étape la plus importante, car elle crée le Google Sheet et les automations (Triggers).

1.  Dans l'éditeur Apps Script, sélectionnez la fonction **`setup`** dans le menu déroulant en haut de l'écran.
2.  Cliquez sur le bouton **Exécuter** (▶️).
3.  **Approbation des Autorisations :**
      * Une fenêtre demandera une autorisation. Cliquez sur **Vérifier les autorisations**.
      * Choisissez votre compte Google.
      * Si l'avertissement "Google n'a pas validé cette application" apparaît, cliquez sur **Paramètres avancés** puis sur **Accéder à [Nom du projet] (dangereux)**.
      * Acceptez toutes les permissions (Agenda, Gmail, Sheets, Déclencheurs).

### Étape 4 : Vérification Finale

1.  **Vérifiez le Google Sheet :** Allez dans votre Google Drive. Un nouveau fichier nommé `Suivi Tâches Agenda` doit avoir été créé, contenant l'onglet `Tâches` avec les en-têtes.
2.  **Vérifiez les Triggers :** Dans l'éditeur Apps Script, allez dans la section **Déclencheurs** (icône réveil ⏰ à gauche). Vous devriez y voir **3 triggers actifs** :
      * `scanAndStoreWeeklyTasks` (Quotidien à 17h00)
      * `sendTomorrowTasksEmail` (Quotidien à 19h00)
      * `sendWeeklyArkSummary` (Dimanche à 19h30)

Le système est désormais en mode automatique. La première analyse sera effectuée à 17h00 aujourd'hui.

-----

## 5\. 🎨 Règles et Catégories

### Critères de Détection

Seuls les événements contenant les mots-clés configurés sont suivis.

| Type de Tâche | Mots-clés de Détection (dans Titre ou Description) | Rôle dans l'Analyse | Couleur Google Agenda Appliquée |
| :--- | :--- | :--- | :--- |
| **Réunion** | `"réunion à préparer"`, `"réunion"` | Focus sur les préparations. | Bleu (configurée dans `CONFIG.COLORS`) |
| **Récurrent** | `"sujet récurrent"` | Mis en avant dans le rapport ARK (suivis longs). | Violet (configurée dans `CONFIG.COLORS`) |
| **Tâche** | `"tâche"`, `"[tâche]"`, `"action"`, etc. | Tâches uniques à suivre. | Orange (configurée dans `CONFIG.COLORS`) |

### Statuts Automatiques (Colonne G du Sheet)

Le statut est calculé dynamiquement à chaque exécution du scan (17h00).

| Statut | Condition | Explication |
| :--- | :--- | :--- |
| **Fait** | Le titre de l'événement contient `[fait]` ou `[terminé]`. | Statut final, ignoré dans les rapports actifs. |
| **À faire** | L'événement commence dans le **futur**. | Prêt à être commencé. |
| **En cours** | L'événement est **aujourd'hui** (ou a commencé et n'est pas encore terminé). | Action immédiate. |
| **Reporté** | L'heure de fin de l'événement est dans le **passé**, mais il n'est **pas** marqué `[fait]`. | Mis en évidence dans le rapport ARK hebdomadaire. |