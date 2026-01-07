#!/usr/bin/env python3
"""
Exemple d'intégration avec Claude pour analyser les libellés Gmail
Ce script montre comment utiliser claude_helper.py pour préparer des prompts Claude
"""

import sys
import os
import json

# Ajouter le répertoire Scripts au path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from claude_helper import (
        creer_prompt_claude,
        analyser_labels_avec_claude,
        suggerer_reorganisation,
        creer_filtres_gmail,
        formater_pour_api_anthropic
    )
    from gmail_labels_exporter import get_gmail_service, get_all_labels
except ImportError as e:
    print(f"❌ Erreur d'import: {e}")
    print("Assurez-vous que claude_helper.py et gmail_labels_exporter.py sont disponibles")
    sys.exit(1)


def exemple_1_prompt_simple():
    """
    Exemple 1: Créer un prompt simple pour Claude
    """
    print("\n" + "=" * 80)
    print("EXEMPLE 1: Prompt simple")
    print("=" * 80)

    # Créer une conversation
    messages = [
        {"role": "user", "content": "Bonjour Claude, je voudrais de l'aide pour organiser mes emails Gmail."},
        {"role": "agent", "content": "Bonjour! Je serais ravi de vous aider à organiser vos emails Gmail. Que souhaitez-vous faire exactement?"},
        {"role": "user", "content": "J'ai trop de libellés et c'est le désordre. Peux-tu m'aider à faire le tri?"}
    ]

    # Générer le prompt
    prompt_data = creer_prompt_claude(messages)

    print("\nPrompt généré:")
    print("-" * 80)
    print(prompt_data['prompt'])
    print("-" * 80)


def exemple_2_analyser_labels():
    """
    Exemple 2: Analyser les libellés Gmail avec Claude
    """
    print("\n" + "=" * 80)
    print("EXEMPLE 2: Analyser les libellés Gmail")
    print("=" * 80)

    # Charger les libellés depuis le fichier JSON
    try:
        # D'abord essayer dans le dossier outputs/
        if os.path.exists('outputs/gmail_labels.json'):
            labels_file = 'outputs/gmail_labels.json'
        elif os.path.exists('gmail_labels.json'):
            labels_file = 'gmail_labels.json'
        else:
            print("\n⚠️  Fichier gmail_labels.json non trouvé")
            print("Exécutez d'abord: python gmail_labels_exporter.py")
            return

        with open(labels_file, 'r', encoding='utf-8') as f:
            labels = json.load(f)

        print(f"\n✅ {len(labels)} libellés chargés depuis {labels_file}")

        # Créer un prompt d'analyse
        question = "Quels sont les 5 libellés avec le plus de messages non lus? Suggère des actions pour chacun."
        prompt_data = analyser_labels_avec_claude(labels, question)

        print("\nPrompt d'analyse généré:")
        print("-" * 80)
        print(prompt_data['prompt'][:500] + "...")  # Afficher les premiers 500 caractères
        print("-" * 80)

        # Sauvegarder le prompt pour référence
        with open('outputs/exemple_prompt_analyse.txt', 'w', encoding='utf-8') as f:
            f.write(prompt_data['prompt'])
        print("\n💾 Prompt complet sauvegardé dans: outputs/exemple_prompt_analyse.txt")

    except Exception as e:
        print(f"\n❌ Erreur: {e}")


def exemple_3_suggerer_reorganisation():
    """
    Exemple 3: Obtenir des suggestions de réorganisation
    """
    print("\n" + "=" * 80)
    print("EXEMPLE 3: Suggestions de réorganisation")
    print("=" * 80)

    try:
        # Charger les libellés
        labels_file = 'outputs/gmail_labels.json' if os.path.exists('outputs/gmail_labels.json') else 'gmail_labels.json'

        with open(labels_file, 'r', encoding='utf-8') as f:
            labels = json.load(f)

        print(f"\n✅ {len(labels)} libellés chargés")

        # Créer un prompt de réorganisation
        prompt_data = suggerer_reorganisation(labels)

        print("\nPrompt de réorganisation généré:")
        print("-" * 80)
        print(prompt_data['prompt'][:500] + "...")
        print("-" * 80)

        # Sauvegarder
        with open('outputs/exemple_prompt_reorganisation.txt', 'w', encoding='utf-8') as f:
            f.write(prompt_data['prompt'])
        print("\n💾 Prompt sauvegardé dans: outputs/exemple_prompt_reorganisation.txt")

    except FileNotFoundError:
        print("\n⚠️  Fichier gmail_labels.json non trouvé")
        print("Exécutez d'abord: python gmail_labels_exporter.py")
    except Exception as e:
        print(f"\n❌ Erreur: {e}")


def exemple_4_creer_filtres():
    """
    Exemple 4: Générer des suggestions de filtres Gmail
    """
    print("\n" + "=" * 80)
    print("EXEMPLE 4: Suggestions de filtres Gmail")
    print("=" * 80)

    try:
        labels_file = 'outputs/gmail_labels.json' if os.path.exists('outputs/gmail_labels.json') else 'gmail_labels.json'

        with open(labels_file, 'r', encoding='utf-8') as f:
            labels = json.load(f)

        print(f"\n✅ {len(labels)} libellés chargés")

        # Créer un prompt pour les filtres
        prompt_data = creer_filtres_gmail(labels)

        print("\nPrompt pour filtres Gmail généré:")
        print("-" * 80)
        print(prompt_data['prompt'][:500] + "...")
        print("-" * 80)

        # Sauvegarder
        with open('outputs/exemple_prompt_filtres.txt', 'w', encoding='utf-8') as f:
            f.write(prompt_data['prompt'])
        print("\n💾 Prompt sauvegardé dans: outputs/exemple_prompt_filtres.txt")

    except FileNotFoundError:
        print("\n⚠️  Fichier gmail_labels.json non trouvé")
    except Exception as e:
        print(f"\n❌ Erreur: {e}")


def exemple_5_format_api_anthropic():
    """
    Exemple 5: Formater pour l'API Anthropic
    """
    print("\n" + "=" * 80)
    print("EXEMPLE 5: Format pour l'API Anthropic")
    print("=" * 80)

    # Créer un prompt simple
    messages = [
        {"role": "user", "content": "Aide-moi à mieux organiser mes libellés Gmail"}
    ]

    prompt_data = creer_prompt_claude(messages)

    # Formater pour l'API
    api_request = formater_pour_api_anthropic(
        prompt_data,
        model="claude-3-sonnet-20240229",
        max_tokens=2048
    )

    print("\nRequête API formatée:")
    print("-" * 80)
    print(json.dumps(api_request, indent=2, ensure_ascii=False))
    print("-" * 80)

    print("\n📝 Note: Pour utiliser l'API Anthropic:")
    print("  1. Installez: pip install anthropic")
    print("  2. Configurez votre clé API: export ANTHROPIC_API_KEY=your_key")
    print("  3. Utilisez le SDK Anthropic pour envoyer la requête")


def exemple_6_export_direct():
    """
    Exemple 6: Export direct depuis Gmail et analyse
    """
    print("\n" + "=" * 80)
    print("EXEMPLE 6: Export direct et analyse")
    print("=" * 80)

    try:
        # Connexion à Gmail
        print("\n🔐 Connexion à Gmail...")
        service = get_gmail_service()

        if not service:
            print("❌ Impossible de se connecter à Gmail")
            return

        print("✅ Connecté!")

        # Récupération des libellés
        print("\n📥 Récupération des libellés...")
        labels = get_all_labels(service)
        print(f"✅ {len(labels)} libellés récupérés")

        # Analyse directe
        question = "Identifie les libellés qui semblent être des doublons ou mal nommés"
        prompt_data = analyser_labels_avec_claude(labels, question)

        print("\nPrompt d'analyse généré directement depuis Gmail:")
        print("-" * 80)
        print(prompt_data['prompt'][:300] + "...")
        print("-" * 80)

        # Sauvegarder
        os.makedirs('outputs', exist_ok=True)
        with open('outputs/exemple_prompt_direct.txt', 'w', encoding='utf-8') as f:
            f.write(prompt_data['prompt'])
        print("\n💾 Prompt sauvegardé dans: outputs/exemple_prompt_direct.txt")

    except Exception as e:
        print(f"\n❌ Erreur: {e}")
        import traceback
        traceback.print_exc()


def main():
    """
    Fonction principale - Exécute tous les exemples
    """
    print("\n" + "=" * 80)
    print("EXEMPLES D'INTÉGRATION CLAUDE")
    print("=" * 80)
    print("\nCe script démontre comment utiliser claude_helper.py pour:")
    print("  - Créer des prompts structurés pour Claude")
    print("  - Analyser vos libellés Gmail")
    print("  - Obtenir des suggestions de réorganisation")
    print("  - Générer des idées de filtres automatiques")
    print("\n" + "=" * 80)

    try:
        # Créer le dossier outputs
        os.makedirs('outputs', exist_ok=True)

        # Exécuter tous les exemples
        exemple_1_prompt_simple()
        exemple_2_analyser_labels()
        exemple_3_suggerer_reorganisation()
        exemple_4_creer_filtres()
        exemple_5_format_api_anthropic()
        exemple_6_export_direct()

        print("\n" + "=" * 80)
        print("✅ TOUS LES EXEMPLES TERMINÉS!")
        print("=" * 80)
        print("\nFichiers créés dans outputs/:")
        print("  - exemple_prompt_analyse.txt")
        print("  - exemple_prompt_reorganisation.txt")
        print("  - exemple_prompt_filtres.txt")
        print("  - exemple_prompt_direct.txt")
        print("\nVous pouvez utiliser ces prompts avec Claude (via l'interface web")
        print("ou l'API Anthropic) pour obtenir de l'aide sur l'organisation de vos emails.")
        print()

    except KeyboardInterrupt:
        print("\n\n⚠️  Script interrompu par l'utilisateur")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Erreur: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
