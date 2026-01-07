#!/usr/bin/env python3
"""
RESTAURATION D'URGENCE DES LABELS GMAIL
Restaure tous les labels depuis le fichier d'export JSON
"""

import json
import pickle
import os
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
import time

# Scopes nécessaires
SCOPES = ['https://www.googleapis.com/auth/gmail.labels']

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

def restore_labels_from_export(export_file):
    """Restaure tous les labels depuis l'export JSON"""
    
    print(f"🔄 Lecture du fichier d'export : {export_file}")
    
    with open(export_file, 'r', encoding='utf-8') as f:
        labels_data = json.load(f)
    
    print(f"📊 {len(labels_data)} labels trouvés dans l'export")
    
    # Authentification
    print("🔐 Authentification Gmail...")
    service = get_gmail_service()
    
    # Récupérer les labels actuels
    print("📋 Récupération des labels actuels...")
    try:
        results = service.users().labels().list(userId='me').execute()
        existing_labels = results.get('labels', [])
        existing_names = {label['name'] for label in existing_labels if label['type'] == 'user'}
        print(f"✅ {len(existing_names)} labels actuellement présents")
    except HttpError as error:
        print(f'❌ Erreur lors de la récupération des labels: {error}')
        return
    
    # Restaurer les labels manquants
    created = 0
    skipped = 0
    errors = 0
    
    print("\n🔧 Restauration des labels...")
    
    for label_data in labels_data:
        label_name = label_data.get('name')
        
        if not label_name:
            continue
        
        # Vérifier si le label existe déjà
        if label_name in existing_names:
            skipped += 1
            continue
        
        # Créer le label
        try:
            label_object = {
                'name': label_name,
                'labelListVisibility': label_data.get('labelListVisibility', 'labelShow'),
                'messageListVisibility': label_data.get('messageListVisibility', 'show')
            }
            
            # Ajouter la couleur si présente
            if 'color' in label_data:
                label_object['color'] = label_data['color']
            
            service.users().labels().create(userId='me', body=label_object).execute()
            created += 1
            print(f"✅ Créé: {label_name}")
            
            # Pause pour éviter rate limiting
            time.sleep(0.1)
            
        except HttpError as error:
            errors += 1
            print(f"❌ Erreur pour '{label_name}': {error}")
    
    # Résumé
    print("\n" + "="*60)
    print("📊 RÉSUMÉ DE LA RESTAURATION")
    print("="*60)
    print(f"✅ Labels créés : {created}")
    print(f"⏭️  Labels déjà présents : {skipped}")
    print(f"❌ Erreurs : {errors}")
    print(f"📊 Total traité : {len(labels_data)}")
    print("="*60)

if __name__ == "__main__":
    import sys
    
    print("="*60)
    print("🚨 RESTAURATION D'URGENCE DES LABELS GMAIL")
    print("="*60)
    
    # Chercher le fichier d'export
    export_files = []
    for filename in os.listdir('.'):
        if filename.startswith('labels_') and filename.endswith('.json'):
            export_files.append(filename)
        elif filename.startswith('export_') and filename.endswith('.json'):
            export_files.append(filename)
    
    if not export_files:
        print("❌ ERREUR: Aucun fichier d'export trouvé!")
        print("Cherchez un fichier nommé 'labels_*.json' ou 'export_*.json'")
        sys.exit(1)
    
    # Si plusieurs fichiers, prendre le plus récent
    export_files.sort(reverse=True)
    export_file = export_files[0]
    
    print(f"\n📁 Fichier d'export trouvé: {export_file}")
    
    # Demander confirmation
    response = input(f"\n⚠️  Voulez-vous restaurer les labels depuis '{export_file}' ? (OUI pour confirmer): ")
    
    if response != "OUI":
        print("❌ Restauration annulée")
        sys.exit(0)
    
    # Restaurer
    restore_labels_from_export(export_file)
    
    print("\n✅ RESTAURATION TERMINÉE!")
    print("\nVérifiez vos labels dans Gmail: https://mail.google.com/mail/u/0/#settings/labels")
