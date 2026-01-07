#!/usr/bin/env python3
"""
Exemple d'utilisation du module gmail_labels_exporter
Ce script montre comment réutiliser les fonctions d'export dans vos propres projets
"""

import sys
import os

# Ajouter le répertoire Scripts au path pour importer les modules
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from gmail_labels_exporter import (
        get_gmail_service,
        get_all_labels,
        export_to_txt,
        export_to_csv,
        export_to_json,
        display_hierarchy
    )
except ImportError:
    print("❌ Erreur: Impossible d'importer gmail_labels_exporter")
    print("Assurez-vous que gmail_labels_exporter.py est dans le même dossier")
    sys.exit(1)


def exemple_export_personnalise():
    """
    Exemple: Export personnalisé avec filtrage des libellés
    """
    print("=" * 80)
    print("EXEMPLE 1: Export personnalisé avec filtrage")
    print("=" * 80)

    # Connexion au service Gmail
    print("\n🔐 Connexion à Gmail...")
    service = get_gmail_service()

    if not service:
        print("❌ Impossible de se connecter à Gmail")
        return

    print("✅ Connecté!")

    # Récupération de tous les libellés
    print("\n📥 Récupération des libellés...")
    all_labels = get_all_labels(service)

    # Filtrer uniquement les libellés personnalisés
    custom_labels = [l for l in all_labels if l['type'] == 'user']

    print(f"✅ {len(custom_labels)} libellés personnalisés trouvés")

    # Export des libellés personnalisés uniquement
    print("\n💾 Export des libellés personnalisés...")
    export_to_json(custom_labels, 'outputs/custom_labels_only.json')
    print("✅ Export terminé!")


def exemple_statistiques():
    """
    Exemple: Afficher des statistiques détaillées
    """
    print("\n" + "=" * 80)
    print("EXEMPLE 2: Statistiques détaillées")
    print("=" * 80)

    # Connexion
    service = get_gmail_service()
    if not service:
        return

    # Récupération des libellés
    labels = get_all_labels(service)

    # Calculer des statistiques
    total_messages = sum(l.get('messagesTotal', 0) for l in labels)
    total_unread = sum(l.get('messagesUnread', 0) for l in labels)

    print("\n📊 STATISTIQUES GLOBALES")
    print("-" * 80)
    print(f"  Total de libellés:        {len(labels)}")
    print(f"  Total de messages:        {total_messages}")
    print(f"  Messages non lus:         {total_unread}")
    print(f"  Taux de lecture:          {((total_messages - total_unread) / total_messages * 100) if total_messages > 0 else 0:.1f}%")

    # Top 10 des libellés les plus utilisés
    custom_labels = [l for l in labels if l['type'] == 'user']
    top_labels = sorted(custom_labels, key=lambda x: x.get('messagesTotal', 0), reverse=True)[:10]

    print("\n🏆 TOP 10 DES LIBELLÉS LES PLUS UTILISÉS")
    print("-" * 80)
    for i, label in enumerate(top_labels, 1):
        name = label.get('name', 'Unknown')
        total = label.get('messagesTotal', 0)
        unread = label.get('messagesUnread', 0)
        print(f"  {i:2d}. {name:<40} - {total:5d} messages ({unread:4d} non lus)")


def exemple_recherche_hierarchique():
    """
    Exemple: Rechercher des libellés dans une hiérarchie
    """
    print("\n" + "=" * 80)
    print("EXEMPLE 3: Recherche hiérarchique")
    print("=" * 80)

    service = get_gmail_service()
    if not service:
        return

    labels = get_all_labels(service)

    # Rechercher tous les sous-libellés d'un libellé parent
    parent_name = "Ai_Outid"  # Changez selon vos besoins

    print(f"\n🔍 Recherche des sous-libellés de '{parent_name}':")
    print("-" * 80)

    sub_labels = [
        l for l in labels
        if l.get('name', '').startswith(f"{parent_name}/")
    ]

    if sub_labels:
        for label in sorted(sub_labels, key=lambda x: x.get('name', '')):
            name = label.get('name', '')
            # Enlever le préfixe parent pour l'affichage
            display_name = name.replace(f"{parent_name}/", "  ├── ")
            print(f"{display_name}")
    else:
        print(f"  Aucun sous-libellé trouvé pour '{parent_name}'")


def exemple_export_vers_outputs():
    """
    Exemple: Exporter tous les formats dans le dossier outputs/
    """
    print("\n" + "=" * 80)
    print("EXEMPLE 4: Export vers outputs/")
    print("=" * 80)

    service = get_gmail_service()
    if not service:
        return

    labels = get_all_labels(service)

    # Créer le dossier outputs s'il n'existe pas
    os.makedirs('outputs', exist_ok=True)

    print("\n💾 Export de tous les formats...")
    export_to_txt(labels, 'outputs/gmail_labels.txt')
    export_to_csv(labels, 'outputs/gmail_labels.csv')
    export_to_json(labels, 'outputs/gmail_labels.json')

    print("\n✅ Tous les fichiers ont été exportés dans le dossier outputs/")


def main():
    """
    Fonction principale - Exécute tous les exemples
    """
    print("\n" + "=" * 80)
    print("EXEMPLES D'UTILISATION - Gmail Labels Exporter")
    print("=" * 80)
    print("\nCe script démontre comment réutiliser les fonctions du module")
    print("gmail_labels_exporter dans vos propres projets Python.")
    print("\n" + "=" * 80)

    try:
        # Exemple 1
        exemple_export_personnalise()

        # Exemple 2
        exemple_statistiques()

        # Exemple 3
        exemple_recherche_hierarchique()

        # Exemple 4
        exemple_export_vers_outputs()

        print("\n" + "=" * 80)
        print("✅ TOUS LES EXEMPLES TERMINÉS!")
        print("=" * 80)
        print("\nConsultez le code source de ce fichier pour voir comment")
        print("réutiliser ces fonctions dans vos propres projets.")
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
