#!/usr/bin/env python3
"""
Module d'intégration Claude pour le projet Gmail Labels Exporter
Ce module fournit des fonctions utilitaires pour formater des prompts Claude
et interagir avec l'API Claude (Anthropic).

Auteur: Claude Assistant
Date: 2024
"""

from typing import List, Dict, Any, Optional


def creer_prompt_claude(messages: List[Dict[str, str]]) -> Dict[str, str]:
    """
    Formate une liste de messages en un prompt structuré pour Claude.

    Args:
        messages: Liste de dictionnaires avec les clés 'role' et 'content'
                  role peut être 'user' ou 'agent'

    Returns:
        Dictionnaire contenant le prompt formaté

    Exemple:
        >>> messages = [
        ...     {"role": "user", "content": "Bonjour Claude!"},
        ...     {"role": "agent", "content": "Bonjour! Comment puis-je vous aider?"},
        ...     {"role": "user", "content": "Analyse mes libellés Gmail"}
        ... ]
        >>> prompt_data = creer_prompt_claude(messages)
        >>> print(prompt_data['prompt'])
    """
    prompt = ""

    # Mapping des rôles vers le format Claude
    role_dict = {
        "user": "Human",
        "agent": "Assistant",
    }

    # Construire le prompt en concaténant les messages
    for item in messages:
        role = role_dict.get(item['role'], 'Human')
        prompt += f"{role}: {item['content']}\n\n"

    # Ajouter le préfixe pour la réponse de l'assistant
    prompt += "Assistant:"

    return {"prompt": prompt}


def analyser_labels_avec_claude(labels_data: List[Dict[str, Any]],
                                question: str) -> Dict[str, str]:
    """
    Prépare un prompt Claude pour analyser des libellés Gmail.

    Args:
        labels_data: Liste des libellés Gmail (format JSON)
        question: Question ou instruction pour Claude

    Returns:
        Prompt formaté prêt à être envoyé à Claude

    Exemple:
        >>> import json
        >>> with open('gmail_labels.json', 'r') as f:
        ...     labels = json.load(f)
        >>> prompt = analyser_labels_avec_claude(
        ...     labels,
        ...     "Identifie les libellés en double ou mal organisés"
        ... )
    """
    # Préparer un résumé des libellés
    labels_summary = f"J'ai {len(labels_data)} libellés Gmail:\n\n"

    # Séparer système et personnalisés
    system_labels = [l for l in labels_data if l.get('type') == 'system']
    custom_labels = [l for l in labels_data if l.get('type') == 'user']

    labels_summary += f"- {len(system_labels)} libellés système\n"
    labels_summary += f"- {len(custom_labels)} libellés personnalisés\n\n"

    # Lister les libellés personnalisés
    labels_summary += "Libellés personnalisés:\n"
    for label in sorted(custom_labels[:50], key=lambda x: x.get('name', '')):
        name = label.get('name', 'Unknown')
        total = label.get('messagesTotal', 0)
        unread = label.get('messagesUnread', 0)
        labels_summary += f"- {name} (Total: {total}, Non lus: {unread})\n"

    if len(custom_labels) > 50:
        labels_summary += f"\n... et {len(custom_labels) - 50} autres libellés\n"

    # Créer le prompt
    messages = [
        {
            "role": "user",
            "content": f"{labels_summary}\n\n{question}"
        }
    ]

    return creer_prompt_claude(messages)


def suggerer_reorganisation(labels_data: List[Dict[str, Any]]) -> Dict[str, str]:
    """
    Crée un prompt pour demander à Claude de suggérer une réorganisation
    des libellés Gmail.

    Args:
        labels_data: Liste des libellés Gmail

    Returns:
        Prompt formaté pour obtenir des suggestions de réorganisation
    """
    question = """
    Analyse cette structure de libellés et suggère:
    1. Une meilleure organisation hiérarchique
    2. Les libellés qui pourraient être fusionnés
    3. Les libellés qui devraient être supprimés
    4. Une nomenclature cohérente

    Fournis une réponse structurée et actionnable.
    """

    return analyser_labels_avec_claude(labels_data, question.strip())


def creer_filtres_gmail(labels_data: List[Dict[str, Any]]) -> Dict[str, str]:
    """
    Crée un prompt pour demander à Claude de suggérer des filtres Gmail
    automatiques basés sur les libellés existants.

    Args:
        labels_data: Liste des libellés Gmail

    Returns:
        Prompt formaté pour obtenir des suggestions de filtres
    """
    question = """
    En analysant ces libellés, suggère des filtres Gmail automatiques
    pertinents qui pourraient m'aider à mieux organiser mes emails.

    Pour chaque filtre suggéré, fournis:
    1. Le critère de filtrage (from:, to:, subject:, has:, etc.)
    2. L'action à effectuer (appliquer un libellé, archiver, etc.)
    3. La justification

    Limite-toi aux 10 filtres les plus utiles.
    """

    return analyser_labels_avec_claude(labels_data, question.strip())


def formater_pour_api_anthropic(prompt_data: Dict[str, str],
                                 model: str = "claude-3-sonnet-20240229",
                                 max_tokens: int = 1024) -> Dict[str, Any]:
    """
    Formate un prompt pour l'API Anthropic (Claude).

    Args:
        prompt_data: Données du prompt (résultat de creer_prompt_claude)
        model: Nom du modèle Claude à utiliser
        max_tokens: Nombre maximum de tokens dans la réponse

    Returns:
        Dictionnaire formaté pour l'API Anthropic

    Note:
        Cette fonction prépare les données, mais n'effectue pas l'appel API.
        Vous devez installer `anthropic` et configurer votre clé API.
    """
    return {
        "model": model,
        "prompt": prompt_data["prompt"],
        "max_tokens_to_sample": max_tokens,
        "temperature": 0.7,
    }


# Fonction d'exemple pour montrer l'utilisation complète
def exemple_complet():
    """
    Exemple complet d'utilisation du module claude_helper.
    """
    import json

    print("Exemple d'utilisation du module claude_helper\n")
    print("=" * 80)

    # Exemple 1: Créer un prompt simple
    print("\n1. Créer un prompt simple:")
    messages = [
        {"role": "user", "content": "Bonjour Claude!"},
        {"role": "agent", "content": "Bonjour! Comment puis-je vous aider aujourd'hui?"},
        {"role": "user", "content": "Aide-moi à organiser mes emails"}
    ]
    prompt = creer_prompt_claude(messages)
    print(prompt['prompt'])

    # Exemple 2: Analyser des libellés (si le fichier existe)
    print("\n2. Analyser des libellés Gmail:")
    try:
        with open('gmail_labels.json', 'r', encoding='utf-8') as f:
            labels = json.load(f)

        prompt = analyser_labels_avec_claude(
            labels,
            "Quels sont les libellés les plus utilisés?"
        )
        print(f"Prompt créé avec {len(labels)} libellés")
    except FileNotFoundError:
        print("Fichier gmail_labels.json non trouvé. Exécutez d'abord gmail_labels_exporter.py")

    print("\n" + "=" * 80)


if __name__ == "__main__":
    exemple_complet()
