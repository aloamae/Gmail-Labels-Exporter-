# -*- coding: utf-8 -*-
"""
MIGRATION INTELLIGENTE DES EMAILS VERS LES NOUVEAUX LABELS
Applique automatiquement les nouveaux labels basés sur le mapping CSV
"""

import csv
import pickle
import os
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
import time
from collections import defaultdict

# Scopes nécessaires
SCOPES = ['https://www.googleapis.com/auth/gmail.modify']

def get_gmail_service():
    """Authentification Gmail API"""
    creds = None
    
    if os.path.exists('token.pickle'):
        with open('token.pickle', 'rb') as token:
            creds = pickle.load(token)
    
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                'credentials.json', SCOPES)
            creds = flow.run_local_server(port=0)
        
        with open('token.pickle', 'wb') as token:
            pickle.dump(creds, token)
    
    return build('gmail', 'v1', credentials=creds)

def load_mapping(csv_file):
    """Charge le mapping ancien → nouveau depuis le CSV"""
    
    mapping = {}
    
    print(f"📂 Chargement du mapping depuis : {csv_file}\n")
    
    with open(csv_file, 'r', encoding='utf-8-sig') as f:
        reader = csv.DictReader(f)
        
        for row in reader:
            ancien = row.get('Ancien_Label', '').strip()
            nouveau = row.get('Nouveau_Label', '').strip()
            
            if ancien and nouveau and not ancien.startswith('_PARENT_'):
                mapping[ancien] = nouveau
    
    print(f"✅ {len(mapping)} mappings chargés\n")
    return mapping

def get_label_maps(service):
    """Récupère les mappings nom→id et id→nom"""
    
    print("📋 Récupération des labels Gmail...")
    results = service.users().labels().list(userId='me').execute()
    labels = results.get('labels', [])
    
    name_to_id = {}
    id_to_name = {}
    
    for label in labels:
        name_to_id[label['name']] = label['id']
        id_to_name[label['id']] = label['name']
    
    print(f"✅ {len(name_to_id)} labels trouvés\n")
    return name_to_id, id_to_name

def migrate_emails(csv_file='mapping_complet.csv', limit=None):
    """Migre les emails vers les nouveaux labels"""
    
    print("=" * 70)
    print("🚨 MIGRATION INTELLIGENTE DES EMAILS")
    print("=" * 70)
    print()
    
    # Charger le mapping
    mapping = load_mapping(csv_file)
    
    # Authentification
    print("🔐 Authentification Gmail...")
    service = get_gmail_service()
    
    # Récupérer les labels
    name_to_id, id_to_name = get_label_maps(service)
    
    # Demander confirmation
    if limit:
        print(f"⚠️  Mode TEST : Traitement des {limit} premiers emails seulement")
    else:
        print(f"⚠️  ATTENTION : Traitement de TOUS les emails!")
    
    response = input("\n   Continuer ? (OUI pour confirmer) : ")
    
    if response != "OUI":
        print("\n❌ Migration annulée")
        return
    
    # Récupérer tous les emails
    print("\n📧 Récupération des emails Gmail...")
    
    try:
        # Récupérer la liste des emails (par batch de 500)
        all_message_ids = []
        page_token = None
        
        while True:
            results = service.users().messages().list(
                userId='me',
                maxResults=500,
                pageToken=page_token
            ).execute()
            
            messages = results.get('messages', [])
            all_message_ids.extend([msg['id'] for msg in messages])
            
            print(f"   {len(all_message_ids)} emails récupérés...")
            
            page_token = results.get('nextPageToken')
            if not page_token or (limit and len(all_message_ids) >= limit):
                break
        
        if limit:
            all_message_ids = all_message_ids[:limit]
        
        print(f"\n✅ {len(all_message_ids)} emails à traiter\n")
        
    except HttpError as error:
        print(f"❌ Erreur : {error}")
        return
    
    # Traiter chaque email
    migrated = 0
    skipped = 0
    errors = 0
    
    print("🔧 Migration en cours...\n")
    
    for i, message_id in enumerate(all_message_ids, 1):
        try:
            # Récupérer les détails de l'email
            message = service.users().messages().get(
                userId='me',
                id=message_id,
                format='metadata',
                metadataHeaders=['Subject', 'From']
            ).execute()
            
            # Labels actuels
            current_label_ids = message.get('labelIds', [])
            current_label_names = [id_to_name.get(lid, lid) for lid in current_label_ids]
            
            # Nouveaux labels à appliquer
            new_label_ids_to_add = set()
            
            for current_label in current_label_names:
                # Chercher si ce label a un mapping
                if current_label in mapping:
                    new_label_name = mapping[current_label]
                    
                    if new_label_name in name_to_id:
                        new_label_ids_to_add.add(name_to_id[new_label_name])
            
            # Appliquer les nouveaux labels
            if new_label_ids_to_add:
                service.users().messages().modify(
                    userId='me',
                    id=message_id,
                    body={'addLabelIds': list(new_label_ids_to_add)}
                ).execute()
                
                migrated += 1
                
                # Afficher progression tous les 50 emails
                if migrated % 50 == 0:
                    print(f"✅ {migrated}/{len(all_message_ids)} emails migrés...")
            else:
                skipped += 1
            
            # Pause pour éviter rate limiting
            time.sleep(0.05)
            
        except HttpError as error:
            errors += 1
            if errors <= 5:
                print(f"❌ Erreur pour email {message_id}: {error}")
    
    # Résumé
    print("\n" + "=" * 70)
    print("📊 RÉSUMÉ DE LA MIGRATION")
    print("=" * 70)
    print(f"✅ Emails migrés     : {migrated}")
    print(f"⏭️  Emails ignorés    : {skipped}")
    print(f"❌ Erreurs           : {errors}")
    print(f"📊 Total traité      : {len(all_message_ids)}")
    print("=" * 70)
    
    if migrated > 0:
        print("\n✅ MIGRATION TERMINÉE!\n")
        print("🌐 Vérifiez dans Gmail que vos emails ont les nouveaux labels\n")
        print("⚠️  NOTE : Les anciens labels sont conservés.")
        print("   Vous pouvez les supprimer manuellement si souhaité.\n")

if __name__ == "__main__":
    import sys
    
    print("\n🎯 CHOISISSEZ LE MODE:\n")
    print("   1. MODE TEST (100 premiers emails)")
    print("   2. MODE COMPLET (tous les emails)\n")
    
    choice = input("Votre choix (1 ou 2) : ")
    
    limit = None
    if choice == "1":
        limit = 100
        print("\n✅ Mode TEST activé (100 emails)\n")
    elif choice == "2":
        limit = None
        print("\n✅ Mode COMPLET activé (tous les emails)\n")
    else:
        print("❌ Choix invalide")
        input("\nAppuyez sur Entrée pour quitter...")
        sys.exit(1)
    
    try:
        migrate_emails(limit=limit)
    except KeyboardInterrupt:
        print("\n\n❌ Migration interrompue par l'utilisateur")
    except Exception as e:
        print(f"\n❌ Erreur inattendue : {e}")
        import traceback
        traceback.print_exc()
    
    input("\nAppuyez sur Entrée pour quitter...")
