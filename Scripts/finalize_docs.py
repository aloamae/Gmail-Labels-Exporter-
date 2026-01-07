#!/usr/bin/env python3
"""
Script pour finaliser toute la documentation du projet
"""

import os
import sys

# Obtenir le chemin racine du projet
ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Contenu complet de CLAUDE.md
CLAUDE_MD_FULL = r"""# Intégration de Claude - Documentation Complète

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

Claude utilise un format conversationnel qui alterne entre `Human` et `Assistant`:

```
Human: Bonjour Claude, je voudrais organiser mes libellés Gmail.