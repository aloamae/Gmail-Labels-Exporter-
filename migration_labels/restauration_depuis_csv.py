#!/usr/bin/env python3
"""
RESTAURATION DEPUIS CSV MAPPING
Recrée tous les labels depuis le fichier mapping_complet.csv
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

def restore_from_csv(csv_file):
    """Restaure les labels depuis le CSV mapping"""
    
    print(f"🔄 Lecture du fichier CSV : {csv_file}")
    
    # Lire le CSV
    labels_to_create = set()
    
    with open(csv_file, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            # Label ancien (à restaurer)
            if row.get('label_ancien'):
                labels_to_create.add(row['label_ancien'])
            # Label nouveau (les 108)
            if row.get('label_nouveau'):
                labels_to_create.add(row['label_nouveau'])
    
    print(f"📊 {len(labels_to_create)} labels uniques à créer")
    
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
    
    # Trier les labels par profondeur (parents avant enfants)
    labels_sorted = sorted(labels_to_create, key=lambda x: x.count('/'))
    
    # Créer les labels
    created = 0
    skipped = 0
    errors = 0
    
    print("\n🔧 Création des labels...")
    
    for label_name in labels_sorted:
        # Vérifier si existe déjà
        if label_name in existing_names:
            skipped += 1
            continue
        
        # Créer le label
        try:
            label_object = {
                'name': label_name,
                'labelListVisibility': 'labelShow',
                'messageListVisibility': 'show'
            }
            
            service.users().labels().create(userId='me', body=label_object).execute()
            created += 1
            existing_names.add(label_name)  # Ajouter à la liste des existants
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
    print(f"📊 Total traité : {len(labels_to_create)}")
    print("="*60)

if __name__ == "__main__":
    import sys
    
    print("="*60)
    print("🚨 RESTAURATION DEPUIS CSV MAPPING")
    print("="*60)
    
    # Chercher le fichier CSV
    csv_files = []
    for filename in os.listdir('.'):
        if 'mapping' in filename and filename.endswith('.csv'):
            csv_files.append(filename)
    
    if not csv_files:
        print("❌ ERREUR: Aucun fichier mapping CSV trouvé!")
        print("Cherchez un fichier nommé 'mapping_*.csv'")
        sys.exit(1)
    
    # Si plusieurs fichiers, prendre le plus récent
    csv_files.sort(reverse=True)
    csv_file = csv_files[0]
    
    print(f"\n📁 Fichier CSV trouvé: {csv_file}")
    
    # Demander confirmation
    response = input(f"\n⚠️  Voulez-vous restaurer les labels depuis '{csv_file}' ? (OUI pour confirmer): ")
    
    if response != "OUI":
        print("❌ Restauration annulée")
        sys.exit(0)
    
    # Restaurer
    restore_from_csv(csv_file)
    
    print("\n✅ RESTAURATION TERMINÉE!")
    print("\nVérifiez vos labels dans Gmail: https://mail.google.com/mail/u/0/#settings/labels")
