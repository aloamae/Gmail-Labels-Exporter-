#!/usr/bin/env python3
"""
Script pour configurer la structure complète du projet
Gmail Labels Exporter & Claude Toolkit
"""

import os
import sys

def get_project_root():
    """Retourne le chemin racine du projet"""
    return os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def create_claude_md(root_path):
    """Crée le fichier CLAUDE.md complet"""
    content = r"""# Intégration de Claude - Documentation Complète

Ce document décrit comment intégrer l'assistant IA Claude dans vos projets Python, notamment pour analyser et traiter les données exportées de Gmail.

## Table des Matières

1. [Format du Prompt](#format-du-prompt)
2. [Module Python d'intégration](#module-python-dintégration)
3. [Exemples d'utilisation](#exemples-dutilisation)
4. [Cas d'usage avec Gmail](#cas-dusage-avec-gmail)
5. [Bonnes pratiques](#bonnes-pratiques)

---

## Format du Prompt

L'interaction avec Claude se fait via un système de prompts structurés. Le prompt est une chaîne de caractères qui alterne entre les interventions de l'utilisateur (`Human`) et de l'assistant (`Assistant`).

### Structure de base

```
Human: Question ou instruction de l'utilisateur