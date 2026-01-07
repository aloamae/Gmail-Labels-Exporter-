C'est une excellente idée pour documenter votre projet ! Voici un document de présentation (Readme) des fonctionnalités et de la mise en place technique du script Google Apps Script de suivi des tâches d'agenda.

## 📄 README : Système de Suivi des Tâches d'Agenda

Ce script automatise la transformation de vos événements d'agenda Google sélectionnés (tâches, réunions à préparer, sujets récurrents) en lignes de suivi dans une feuille de calcul, puis génère des rapports d'email quotidiens et hebdomadaires.

---

## 1. 🌟 Fonctionnalités Clés

### A. Synchronisation et Stockage

| Fonctionnalité | Description |
| :--- | :--- |
| **Filtrage Intelligent** | Analyse les titres des événements à l'aide de mots-clés configurables (`[tâche]`, `réunion à préparer`, etc.) pour identifier uniquement les éléments pertinents à suivre. |
| **Feuille de Suivi Centralisée** | Copie les événements filtrés (Titre, Date, Lien, Récurrence) dans un Google Sheet dédié. |
| **Mise à Jour Non Destructive** | Conserve le statut (`À faire`, `Fait`, `Reporté`) que vous modifiez manuellement dans le Google Sheet lors des synchronisations ultérieures. |
| **Nettoyage Automatique** | Supprime les anciennes tâches (terminées et datant de plus d'un an) pour maintenir la performance de la feuille de calcul. |
| **Codage Couleur (Agenda)** | Applique automatiquement des couleurs spécifiques dans l'Agenda aux événements détectés comme Tâches/Réunions pour une meilleure visualisation. |

### B. Rapports et Alertes

| Rapport | Fréquence | Contenu |
| :--- | :--- | :--- |
| **Rapport Quotidien** (`sendTomorrowTasksEmail`) | Tous les jours | Liste les **tâches et réunions à préparer pour le lendemain** qui ne sont pas encore marquées comme "Fait". |
| **Rapport ARK Hebdomadaire** (`sendWeeklyArkSummary`) | Hebdomadaire (Dimanche) | Résumé structuré de la semaine passée, incluant les priorités non terminées, les sujets récurrents traités, les tâches reportées, et un regroupement par jour. |

---

## 2. 🛠️ Architecture Technique

Le projet est structuré en plusieurs fichiers `.gs` (Google Apps Script) qui travaillent ensemble :

| Fichier | Rôle | Fonctions Clés |
| :--- | :--- | :--- |
| **`Config.gs`** | **Configuration** | Contient toutes les variables globales : mots-clés, adresses email, fuseau horaire, noms de la feuille, et horaires des déclencheurs. |
| **`Utils.gs`** | **Utilitaires et Maintenance** | Fonctions de base de gestion des données et de l'environnement : `getOrCreateSheet()`, `getExistingDataMap()`, `updateSheetData()`, `determineEventType()`, **`cleanUpSheet()`**. |
| **`ScanAndStore.gs`** | **Logique Principale (Scan)** | Contient la fonction centrale de lecture de l'Agenda et d'écriture des données dans la feuille : **`processCalendar()`**. |
| **`Reporting.gs`** | **Génération de Rapports** | Contient la logique pour lire les données filtrées du Sheet et envoyer les emails formatés en HTML : **`sendTomorrowTasksEmail()`** et **`sendWeeklyArkSummary()`**. |

### Diagramme du Flux de Données

Le flux est basé sur l'exécution des fonctions par les déclencheurs (triggers) :



$$\text{Agenda Google} \xrightarrow[\text{Quotidien}]{\text{processCalendar()}} \text{Google Sheet (Tâches)} \xrightarrow[\text{Quotidien/Hebdo}]{\text{send...Email()}} \text{Gmail (Rapports)}$$

---

## 3. ⚙️ Mise en Place Technique (Intervention Manuelle Unique)

Une fois le code copié dans les quatre fichiers de votre projet Apps Script, il ne reste que deux étapes manuelles :

### Étape 1 : Configuration Initiale

1.  **Vérifiez `Config.gs` :**
    * Mettez à jour `EMAIL_RECIPIENT` avec votre adresse email.
    * Si une feuille de calcul a été générée lors du débogage, mettez à jour `SPREADSHEET_ID` avec le dernier ID créé pour éviter de créer de nouvelles feuilles à chaque test.
2.  **Exécutez `processCalendar()` :**
    * Sélectionnez la fonction `processCalendar` dans l'éditeur Apps Script et exécutez-la une première fois.
    * **Autorisez l'accès** à Google Agenda et à Gmail lorsque cela est demandé. Cette exécution initiale remplira le Google Sheet.

### Étape 2 : Configuration des Déclencheurs (Triggers)

C'est l'étape qui automatise le script. Vous devez ajouter quatre déclencheurs chronologiques.

1.  Dans l'éditeur Apps Script, cliquez sur l'icône **Horloge** (Déclencheurs) dans la barre latérale.
2.  Ajoutez les quatre entrées suivantes :

| Fonction à Exécuter | Source d'événement | Type de minuteur | Fréquence (selon `CONFIG.gs`) | Objectif |
| :--- | :--- | :--- | :--- | :--- |
| **`processCalendar`** | Minuteur basé sur l'heure | Quotidien | Ex: 17 h - 18 h | Synchronisation des tâches |
| **`cleanUpSheet`** | Minuteur basé sur l'heure | Bihebdomadaire | Ex: 00 h - 01 h | Nettoyage des anciennes lignes "Fait" |
| **`sendTomorrowTasksEmail`** | Minuteur basé sur l'heure | Quotidien | Ex: 19 h - 20 h | Envoi du rapport quotidien |
| **`sendWeeklyArkSummary`** | Minuteur basé sur la semaine | Hebdomadaire | Ex: Dimanche 19 h - 20 h | Envoi du rapport hebdomadaire |

**Conclusion :** Une fois ces étapes terminées, le système est entièrement autonome et fonctionnera selon le calendrier que vous avez défini.