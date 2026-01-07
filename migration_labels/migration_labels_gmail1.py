#!/usr/bin/env python3
"""
Script de Migration Automatique des Libellés Gmail
Auteur: Assistant Claude
Date: Décembre 2024

Ce script:
1. Lit le fichier de correspondance mapping_complet.csv
2. Crée les nouveaux libellés dans Gmail
3. Migre les emails des anciens vers les nouveaux libellés
4. Supprime les anciens libellés (optionnel)
"""

import os
import pickle
import csv
import time
from collections import defaultdict
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

# Portée nécessaire pour gérer les libellés (lecture + écriture)
SCOPES = [
    'https://www.googleapis.com/auth/gmail.modify',
    'https://www.googleapis.com/auth/gmail.labels'
]

# Couleurs pour l'affichage dans le terminal
class Colors:
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKCYAN = '\033[96m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'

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

def load_mapping(filename='mapping_complet1.csv'):
    """Charge le fichier de correspondance"""
    mappings = []
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                mappings.append(row)
        print_success(f"Chargé {len(mappings)} correspondances depuis {filename}")
        return mappings
    except FileNotFoundError:
        print_error(f"Fichier {filename} introuvable!")
        return []

def get_existing_labels(service):
    """Récupère tous les libellés existants"""
    try:
        results = service.users().labels().list(userId='me').execute()
        labels = results.get('labels', [])
        
        # Créer un dictionnaire {nom: id}
        label_dict = {}
        for label in labels:
            if label['type'] == 'user':  # Seulement les libellés perso
                label_dict[label['name']] = label['id']
        
        print_success(f"Récupéré {len(label_dict)} libellés existants")
        return label_dict
    except HttpError as error:
        print_error(f"Erreur lors de la récupération des libellés: {error}")
        return {}

def create_label_with_parents(service, label_name, created_labels):
    """Crée un libellé et tous ses parents si nécessaire"""
    # Si déjà créé, retourner l'ID
    if label_name in created_labels:
        return created_labels[label_name]
    
    # Créer les parents d'abord si c'est un sous-libellé
    if '/' in label_name:
        parts = label_name.split('/')
        # Créer tous les parents
        for i in range(1, len(parts)):
            parent_name = '/'.join(parts[:i])
            if parent_name not in created_labels:
                create_label(service, parent_name, created_labels)
    
    # Créer le libellé lui-même
    return create_label(service, label_name, created_labels)

def create_label(service, label_name, created_labels):
    """Crée un nouveau libellé"""
    # Vérifier si déjà dans le cache
    if label_name in created_labels:
        return created_labels[label_name]
    
    try:
        label_object = {
            'name': label_name,
            'messageListVisibility': 'show',
            'labelListVisibility': 'labelShow'
        }
        
        result = service.users().labels().create(
            userId='me',
            body=label_object
        ).execute()
        
        label_id = result['id']
        created_labels[label_name] = label_id
        print_success(f"Créé: {label_name}")
        return label_id
    
    except HttpError as error:
        if 'Label name exists' in str(error):
            # Récupérer l'ID du libellé existant
            labels = service.users().labels().list(userId='me').execute()
            for label in labels.get('labels', []):
                if label['name'] == label_name:
                    label_id = label['id']
                    created_labels[label_name] = label_id
                    print_warning(f"Existe déjà: {label_name}")
                    return label_id
        else:
            print_error(f"Erreur création {label_name}: {error}")
        return None

def get_messages_with_label(service, label_id, max_results=500):
    """Récupère les IDs des messages avec un libellé donné"""
    try:
        message_ids = []
        page_token = None
        
        while True:
            results = service.users().messages().list(
                userId='me',
                labelIds=[label_id],
                maxResults=max_results,
                pageToken=page_token
            ).execute()
            
            messages = results.get('messages', [])
            message_ids.extend([msg['id'] for msg in messages])
            
            page_token = results.get('nextPageToken')
            if not page_token:
                break
            
            # Pause pour éviter rate limiting
            time.sleep(0.1)
        
        return message_ids
    
    except HttpError as error:
        print_error(f"Erreur récupération messages: {error}")
        return []

def modify_message_labels(service, message_id, add_labels=None, remove_labels=None):
    """Modifie les libellés d'un message"""
    try:
        body = {}
        if add_labels:
            body['addLabelIds'] = add_labels
        if remove_labels:
            body['removeLabelIds'] = remove_labels
        
        service.users().messages().modify(
            userId='me',
            id=message_id,
            body=body
        ).execute()
        
        return True
    except HttpError as error:
        print_error(f"Erreur modification message {message_id}: {error}")
        return False

def delete_label(service, label_id):
    """Supprime un libellé"""
    try:
        service.users().labels().delete(
            userId='me',
            id=label_id
        ).execute()
        return True
    except HttpError as error:
        print_error(f"Erreur suppression libellé: {error}")
        return False

def process_migration(service, mappings, existing_labels, dry_run=True):
    """Traite la migration des libellés"""
    
    print_header(f"DÉBUT DE LA MIGRATION {'(MODE TEST)' if dry_run else '(MODE RÉEL)'}")
    
    stats = {
        'created': 0,
        'migrated': 0,
        'deleted': 0,
        'errors': 0,
        'skipped': 0
    }
    
    # Étape 1: Créer tous les nouveaux libellés
    print_header("ÉTAPE 1: Création des nouveaux libellés")
    new_labels = {}
    
    # Collecter tous les libellés uniques à créer
    labels_to_create = set()
    for mapping in mappings:
        nouveau = mapping['Nouveau_Label']
        action = mapping['Action']
        
        # Ignorer les suppressions
        if action == 'SUPPRIMER':
            continue
        
        if nouveau:
            labels_to_create.add(nouveau)
    
    # Trier par profondeur (parents avant enfants)
    labels_sorted = sorted(labels_to_create, key=lambda x: x.count('/'))
    
    for nouveau in labels_sorted:
        if nouveau not in new_labels:
            if dry_run:
                print_info(f"[TEST] Créerait: {nouveau}")
                new_labels[nouveau] = f"TEST_ID_{nouveau}"
                stats['created'] += 1
            else:
                label_id = create_label_with_parents(service, nouveau, new_labels)
                if label_id:
                    stats['created'] += 1
                    time.sleep(0.2)  # Rate limiting
    
    print_success(f"Nouveaux libellés: {stats['created']}")
    
    # Étape 2: Migrer les emails
    print_header("ÉTAPE 2: Migration des emails")
    
    for mapping in mappings:
        ancien = mapping['Ancien_Label'].strip()
        nouveau = mapping['Nouveau_Label']
        action = mapping['Action']
        notes = mapping.get('Notes', '')
        
        # Vérifier si le libellé ancien existe
        if ancien not in existing_labels:
            if action != 'SUPPRIMER':
                print_warning(f"Libellé introuvable: {ancien} (ignoré)")
            stats['skipped'] += 1
            continue
        
        ancien_id = existing_labels[ancien]
        
        # Traiter selon l'action
        if action == 'SUPPRIMER':
            if dry_run:
                print_info(f"[TEST] Supprimerait: {ancien}")
            else:
                if delete_label(service, ancien_id):
                    print_success(f"Supprimé: {ancien}")
                    stats['deleted'] += 1
                    time.sleep(0.2)
        
        elif action in ['DEPLACER', 'RENOMMER', 'DEPLACER + RENOMMER']:
            # Récupérer les messages avec l'ancien libellé
            message_ids = get_messages_with_label(service, ancien_id)
            
            if not message_ids:
                print_info(f"Aucun message pour: {ancien}")
                stats['skipped'] += 1
                continue
            
            print_info(f"Migration {len(message_ids)} messages: {ancien} → {nouveau}")
            
            if nouveau not in new_labels:
                print_error(f"Nouveau libellé manquant: {nouveau}")
                stats['errors'] += 1
                continue
            
            nouveau_id = new_labels[nouveau]
            
            if dry_run:
                print_info(f"[TEST] Migrerait {len(message_ids)} messages")
                stats['migrated'] += len(message_ids)
            else:
                # Migrer les messages par lots
                batch_size = 100
                for i in range(0, len(message_ids), batch_size):
                    batch = message_ids[i:i+batch_size]
                    for msg_id in batch:
                        if modify_message_labels(service, msg_id, 
                                                add_labels=[nouveau_id],
                                                remove_labels=[ancien_id]):
                            stats['migrated'] += 1
                        else:
                            stats['errors'] += 1
                        time.sleep(0.05)  # Rate limiting
                    
                    print_info(f"Progression: {min(i+batch_size, len(message_ids))}/{len(message_ids)}")
                
                # Supprimer l'ancien libellé
                if delete_label(service, ancien_id):
                    print_success(f"Nettoyé: {ancien}")
                    stats['deleted'] += 1
                    time.sleep(0.2)
        
        elif action == 'FUSIONNER':
            # Similaire à DEPLACER mais ne supprime pas l'ancien
            message_ids = get_messages_with_label(service, ancien_id)
            
            if not message_ids:
                stats['skipped'] += 1
                continue
            
            if nouveau not in new_labels:
                print_error(f"Nouveau libellé manquant: {nouveau}")
                stats['errors'] += 1
                continue
            
            nouveau_id = new_labels[nouveau]
            
            if dry_run:
                print_info(f"[TEST] Fusionnerait {len(message_ids)} messages: {ancien} → {nouveau}")
                stats['migrated'] += len(message_ids)
            else:
                for msg_id in message_ids:
                    if modify_message_labels(service, msg_id, 
                                            add_labels=[nouveau_id],
                                            remove_labels=[ancien_id]):
                        stats['migrated'] += 1
                    else:
                        stats['errors'] += 1
                    time.sleep(0.05)
                
                print_success(f"Fusionné: {ancien} → {nouveau} ({len(message_ids)} msgs)")
    
    # Afficher les statistiques
    print_header("STATISTIQUES DE MIGRATION")
    print(f"Libellés créés:     {stats['created']}")
    print(f"Messages migrés:    {stats['migrated']}")
    print(f"Libellés supprimés: {stats['deleted']}")
    print(f"Libellés ignorés:   {stats['skipped']}")
    print(f"Erreurs:            {stats['errors']}")
    
    return stats

def main():
    """Fonction principale"""
    print_header("🚀 MIGRATION DES LIBELLÉS GMAIL")
    
    # Connexion à Gmail
    print("🔐 Connexion à Gmail...")
    service = get_gmail_service()
    
    if not service:
        return
    
    print_success("Connexion réussie!\n")
    
    # Charger le mapping
    mappings = load_mapping('mapping_complet.csv')
    if not mappings:
        return
    
    # Récupérer les libellés existants
    existing_labels = get_existing_labels(service)
    
    # Demander confirmation
    print(f"\n{Colors.WARNING}{Colors.BOLD}")
    print("⚠️  ATTENTION: Cette opération va modifier vos libellés Gmail!")
    print(f"{Colors.ENDC}")
    
    print("\nMode disponibles:")
    print("  1. MODE TEST (dry-run) - Affiche ce qui serait fait sans rien modifier")
    print("  2. MODE RÉEL - Effectue réellement la migration")
    print("  3. ANNULER\n")
    
    choice = input("Votre choix (1/2/3): ").strip()
    
    if choice == '1':
        print_info("\nMode TEST activé - Aucune modification ne sera faite")
        process_migration(service, mappings, existing_labels, dry_run=True)
    elif choice == '2':
        confirm = input("\n⚠️  Êtes-vous ABSOLUMENT SÛR? Tapez 'OUI' pour confirmer: ")
        if confirm == 'OUI':
            print_warning("\nDémarrage de la migration RÉELLE...")
            process_migration(service, mappings, existing_labels, dry_run=False)
            print_success("\n🎉 Migration terminée!")
        else:
            print_info("Migration annulée")
    else:
        print_info("Opération annulée")
    
    print(f"\n{Colors.BOLD}Merci d'avoir utilisé le script de migration!{Colors.ENDC}\n")

if __name__ == '__main__':
    main()
