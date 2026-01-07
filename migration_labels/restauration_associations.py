# -*- coding: utf-8 -*-
"""
RESTAURATION DES ASSOCIATIONS EMAILS ↔ LABELS
Restaure les labels sur chaque email depuis un export JSON complet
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

def get_label_id_map(service):
    """Récupère le mapping nom_label → id_label"""
    
    print("📋 Récupération des labels Gmail...")
    results = service.users().labels().list(userId='me').execute()
    labels = results.get('labels', [])
    
    label_map = {}
    for label in labels:
        label_map[label['name']] = label['id']
    
    print(f"✅ {len(label_map)} labels trouvés dans Gmail\n")
    return label_map

def restore_email_labels(export_file):
    """Restaure les labels sur tous les emails depuis l'export"""
    
    print("=" * 70)
    print("🚨 RESTAURATION DES ASSOCIATIONS EMAILS ↔ LABELS")
    print("=" * 70)
    print()
    
    # Lire l'export
    print(f"📂 Lecture de l'export : {export_file}")
    
    with open(export_file, 'r', encoding='utf-8') as f:
        emails_data = json.load(f)
    
    print(f"📊 {len(emails_data)} emails trouvés dans l'export\n")
    
    # Authentification
    print("🔐 Authentification Gmail...")
    service = get_gmail_service()
    
    # Récupérer le mapping des labels
    label_map = get_label_id_map(service)
    
    # Demander confirmation
    print(f"⚠️  ATTENTION : Vous allez restaurer les labels sur {len(emails_data)} emails!")
    response = input("\n   Continuer ? (OUI pour confirmer) : ")
    
    if response != "OUI":
        print("\n❌ Restauration annulée")
        return
    
    # Restaurer les labels
    restored = 0
    skipped = 0
    errors = 0
    
    print("\n🔧 Restauration des labels sur les emails...\n")
    
    for i, email_data in enumerate(emails_data, 1):
        email_id = email_data.get('id')
        label_names = email_data.get('labelIds', [])
        
        if not email_id or not label_names:
            skipped += 1
            continue
        
        # Convertir les noms de labels en IDs
        label_ids = []
        for label_name in label_names:
            if label_name in label_map:
                label_ids.append(label_map[label_name])
        
        if not label_ids:
            skipped += 1
            continue
        
        # Appliquer les labels à l'email
        try:
            service.users().messages().modify(
                userId='me',
                id=email_id,
                body={'addLabelIds': label_ids}
            ).execute()
            
            restored += 1
            
            # Afficher progression tous les 50 emails
            if restored % 50 == 0:
                print(f"✅ {restored} emails restaurés...")
            
            # Pause pour éviter rate limiting
            time.sleep(0.1)
            
        except HttpError as error:
            errors += 1
            if errors <= 5:  # Afficher seulement les 5 premières erreurs
                print(f"❌ Erreur pour email {email_id}: {error}")
    
    # Résumé
    print("\n" + "=" * 70)
    print("📊 RÉSUMÉ DE LA RESTAURATION")
    print("=" * 70)
    print(f"✅ Emails restaurés  : {restored}")
    print(f"⏭️  Emails ignorés    : {skipped}")
    print(f"❌ Erreurs           : {errors}")
    print(f"📊 Total traité      : {len(emails_data)}")
    print("=" * 70)
    
    if restored > 0:
        print("\n✅ RESTAURATION TERMINÉE!\n")
        print("🌐 Vérifiez dans Gmail que vos emails ont retrouvé leurs labels\n")

if __name__ == "__main__":
    import sys
    
    # Chercher un fichier d'export
    export_files = []
    for filename in os.listdir('.'):
        if 'email' in filename.lower() and filename.endswith('.json'):
            export_files.append(filename)
        elif 'export' in filename.lower() and filename.endswith('.json'):
            export_files.append(filename)
        elif 'backup' in filename.lower() and filename.endswith('.json'):
            export_files.append(filename)
    
    if not export_files:
        print("❌ ERREUR : Aucun fichier d'export trouvé!")
        print("\n🔍 Cherchez un fichier contenant:")
        print("   - Les IDs des emails")
        print("   - Les labels de chaque email")
        print("\nFormat attendu (JSON):")
        print('[')
        print('  {"id": "18f2b...", "labelIds": ["Label1", "Label2"]},')
        print('  {"id": "18f2c...", "labelIds": ["Label3"]}')
        print(']')
        input("\nAppuyez sur Entrée pour quitter...")
        sys.exit(1)
    
    # Afficher les fichiers trouvés
    if len(export_files) > 1:
        print("📁 Fichiers d'export trouvés:\n")
        for i, f in enumerate(export_files, 1):
            print(f"   {i}. {f}")
        
        choice = input(f"\nQuel fichier utiliser ? (1-{len(export_files)}) : ")
        try:
            export_file = export_files[int(choice) - 1]
        except (ValueError, IndexError):
            print("❌ Choix invalide")
            input("\nAppuyez sur Entrée pour quitter...")
            sys.exit(1)
    else:
        export_file = export_files[0]
    
    print(f"\n📁 Fichier sélectionné : {export_file}\n")
    
    try:
        restore_email_labels(export_file)
    except KeyboardInterrupt:
        print("\n\n❌ Restauration interrompue par l'utilisateur")
    except Exception as e:
        print(f"\n❌ Erreur inattendue : {e}")
        import traceback
        traceback.print_exc()
    
    input("\nAppuyez sur Entrée pour quitter...")
