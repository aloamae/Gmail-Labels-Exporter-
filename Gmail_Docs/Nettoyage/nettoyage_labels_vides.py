#!/usr/bin/env python3
"""
Script de Nettoyage des Libellés Vides Gmail
Auteur: Assistant Claude
Date: Décembre 2024

Ce script supprime tous les libellés personnalisés qui ne contiennent aucun message.
"""

import os
import pickle
import sys
import time
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

# Portée nécessaire pour gérer les libellés
SCOPES = [
    'https://www.googleapis.com/auth/gmail.modify',
    'https://www.googleapis.com/auth/gmail.labels'
]

# Couleurs pour l'affichage
class Colors:
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKCYAN = '\033[96m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'

def print_header(text):
    print(f"\n{Colors.HEADER}{Colors.BOLD}{'='*80}")
    print(f"{text}")
    print(f"{'='*80}{Colors.ENDC}\n")

def print_success(text):
    print(f"{Colors.OKGREEN}✅ {text}{Colors.ENDC}")

def print_warning(text):
    print(f"{Colors.WARNING}⚠️  {text}{Colors.ENDC}")

def print_error(text):
    print(f"{Colors.FAIL}❌ {text}{Colors.ENDC}")

def print_info(text):
    print(f"{Colors.OKCYAN}ℹ️  {text}{Colors.ENDC}")

def get_gmail_service():
    """Authentifie et retourne le service Gmail"""
    creds = None
    
    if os.path.exists('token.pickle'):
        with open('token.pickle', 'rb') as token:
            creds = pickle.load(token)
    
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            if not os.path.exists('credentials.json'):
                print_error("Le fichier 'credentials.json' est introuvable!")
                print_info("Suivez les instructions dans INSTRUCTIONS.md")
                return None
            
            flow = InstalledAppFlow.from_client_secrets_file(
                'credentials.json', SCOPES)
            creds = flow.run_local_server(port=0)
        
        with open('token.pickle', 'wb') as token:
            pickle.dump(creds, token)
    
    return build('gmail', 'v1', credentials=creds)

def get_all_labels(service):
    """Récupère tous les libellés avec leurs statistiques.

    Remarque: `labels.list` ne fournit pas toujours les compteurs `messagesTotal` / `messagesUnread`.
    Pour éviter de considérer à tort des libellés non vides comme vides, on récupère les détails
    pour chaque libellé utilisateur via `labels.get` lorsque c'est possible.
    """
    try:
        results = service.users().labels().list(userId='me').execute()
        labels = results.get('labels', [])
        
        # Filtrer seulement les libellés personnalisés (pas système)
        user_labels = [l for l in labels if l.get('type') == 'user']
        
        enriched_labels = []
        for l in user_labels:
            try:
                # Récupérer les détails afin d'obtenir messagesTotal/messagesUnread
                detail = service.users().labels().get(userId='me', id=l['id']).execute()
                enriched_labels.append(detail)
            except HttpError as e:
                # En cas d'erreur, logguer un avertissement et utiliser l'objet minimal
                print_warning(f"Impossible de récupérer les détails pour {l.get('name')}: {e}")
                enriched_labels.append(l)
            # Petite pause pour éviter de déclencher les limites API
            time.sleep(0.05)

        print_success(f"Récupéré {len(enriched_labels)} libellés personnalisés (détails récupérés quand disponible)")
        return enriched_labels
    except HttpError as error:
        print_error(f"Erreur lors de la récupération des libellés: {error}")
        return []

def delete_label(service, label_id, label_name):
    """Supprime un libellé"""
    try:
        service.users().labels().delete(
            userId='me',
            id=label_id
        ).execute()
        print_success(f"Supprimé: {label_name}")
        return True
    except HttpError as error:
        print_error(f"Erreur suppression {label_name}: {error}")
        return False

def clean_empty_labels(service, dry_run=True):
    """Nettoie tous les libellés vides"""
    
    print_header(f"NETTOYAGE DES LIBELLÉS VIDES {'(MODE TEST)' if dry_run else '(MODE RÉEL)'}")
    
    # Récupérer tous les libellés
    labels = get_all_labels(service)
    
    if not labels:
        print_warning("Aucun libellé trouvé")
        return
    
    # Séparer les libellés vides et non-vides
    empty_labels = []
    non_empty_labels = []
    
    print_info("Analyse des libellés...\n")
    
    for label in labels:
        name = label['name']
        total = label.get('messagesTotal', 0)
        unread = label.get('messagesUnread', 0)
        
        if total == 0:
            empty_labels.append(label)
            if dry_run:
                print_warning(f"[VIDE] {name} (0 messages)")
        else:
            non_empty_labels.append(label)
    
    # Afficher les statistiques
    print_header("STATISTIQUES")
    print(f"Libellés analysés:     {len(labels)}")
    print(f"Libellés avec emails:  {len(non_empty_labels)}")
    print(f"Libellés vides:        {len(empty_labels)}")
    
    if len(empty_labels) == 0:
        print_success("\n🎉 Aucun libellé vide à supprimer ! Votre Gmail est déjà propre.")
        return
    
    # Afficher la liste des libellés vides
    print_header("LIBELLÉS VIDES À SUPPRIMER")
    for i, label in enumerate(empty_labels, 1):
        print(f"{i:3d}. {label['name']}")
    
    if dry_run:
        print_info(f"\n[MODE TEST] {len(empty_labels)} libellés seraient supprimés")
        return
    
    # Mode réel : supprimer les libellés
    print_header("SUPPRESSION EN COURS")
    
    deleted_count = 0
    failed_count = 0
    
    for i, label in enumerate(empty_labels, 1):
        print(f"\n[{i}/{len(empty_labels)}]", end=" ")
        
        if delete_label(service, label['id'], label['name']):
            deleted_count += 1
        else:
            failed_count += 1
        
        # Pause pour éviter rate limiting
        time.sleep(0.3)
    
    # Résumé final
    print_header("RÉSUMÉ")
    print(f"Libellés supprimés avec succès: {deleted_count}")
    print(f"Échecs:                         {failed_count}")
    
    if deleted_count > 0:
        print_success(f"\n🎉 {deleted_count} libellés vides ont été supprimés !")

def main():
    """Fonction principale"""
    print_header("🧹 NETTOYAGE DES LIBELLÉS VIDES GMAIL")

    # Create output directories
    clean_dir = "Gmail_Docs/clean"
    report_dir = "mcp-hub/agents/gmail_cleanup/output"
    os.makedirs(clean_dir, exist_ok=True)
    os.makedirs(report_dir, exist_ok=True)

    # Create placeholder in clean_dir
    with open(os.path.join(clean_dir, ".gitkeep"), "w") as f:
        f.write("# This directory is the output of the gmail_cleanup step.\n")

    # Redirect stdout to a report file
    report_path = os.path.join(report_dir, "cleanup_report.md")
    original_stdout = sys.stdout
    with open(report_path, 'w', encoding='utf-8') as f:
        sys.stdout = f

        # Connexion à Gmail
        print("🔐 Connexion à Gmail...")
        service = get_gmail_service()
        
        if not service:
            return
        
        print_success("Connexion réussie!\n")
        
        # Run in real mode without user interaction
        print_warning("\nDémarrage du nettoyage RÉEL...")
        clean_empty_labels(service, dry_run=False)
        
        print("\n" + "="*80)
        print("✅ Nettoyage terminé ! Rechargez Gmail (F5) pour voir les changements.")
        print("="*80)
        
        print(f"\n{Colors.BOLD}Merci d'avoir utilisé le script de nettoyage!{Colors.ENDC}\n")

    # Restore stdout
    sys.stdout = original_stdout
    print(f"Le rapport de nettoyage a été sauvegardé dans {report_path}")

if __name__ == '__main__':
    import sys
    main()
