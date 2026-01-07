# Intégration de Claude - Documentation Complète

Ce document décrit comment intégrer l'assistant IA Claude dans vos projets Python, notamment pour analyser et traiter les données exportées de Gmail.

## Table des Matières

1. [Format du Prompt](#format-du-prompt)
2. [Module Python d'intégration](#module-python-dintégration)
3. [Exemples d'utilisation](#exemples-dutilisation)
4. [Cas d'usage avec Gmail](#cas-dusage-avec-gmail)
5. [Bonnes pratiques](#bonnes-pratiques)

---

## Format du Prompt

L'interaction avec Claude se fait via un système de prompts structurés.

### Structure de base

Claude utilise un format conversationnel qui alterne entre `Human` et `Assistant`.

Exemple de base:
- Human: Bonjour Claude
- Assistant: Bonjour! Comment puis-je vous aider?
- Human: Aide-moi avec mes emails

Chaque intervention se termine par un double saut de ligne. Le prompt se termine par `Assistant:` pour indiquer que Claude doit répondre.

### Exemple complet

```
Human: Bonjour Claude, je voudrais organiser mes libellés Gmail.