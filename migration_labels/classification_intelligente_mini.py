# -*- coding: utf-8 -*-
"""
CLASSIFICATION INTELLIGENTE DES EMAILS
Analyse expéditeur, sujet et contenu pour appliquer les bons labels
"""

import pickle
import os
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
import time
import re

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

# RÈGLES DE CLASSIFICATION INTELLIGENTES
# Format: (motif, label_à_appliquer, type_recherche)
CLASSIFICATION_RULES = [
    # FINANCES - BANQUES
    ('boursorama', 'FINANCES/BANQUES/Boursorama', 'from'),
    ('lcl.fr', 'FINANCES/BANQUES/LCL', 'from'),
    ('creditmutuel', 'FINANCES/BANQUES/Credit_Mutuel', 'from'),
    ('paypal', 'FINANCES/BANQUES/Paypal', 'from'),
    
    # FINANCES - UTILITIES
    ('edf.fr', 'FINANCES/UTILITIES/Energie/EDF', 'from'),
    ('enedis', 'FINANCES/UTILITIES/Energie/ERDF', 'from'),
    ('free.fr', 'FINANCES/UTILITIES/Telecom/Internet/Free', 'from'),
    ('sosh.fr', 'FINANCES/UTILITIES/Telecom/Mobile/Sosh', 'from'),
    ('sfr.fr', 'FINANCES/UTILITIES/Telecom/Mobile/SFR', 'from'),
    ('bouyguestelecom', 'FINANCES/UTILITIES/Telecom/Mobile/Bouygues', 'from'),
    
    # FINANCES - IMPOTS
    ('impots.gouv', 'FINANCES/IMPOTS/Impots_Gouv', 'from'),
    ('urssaf', 'FINANCES/IMPOTS', 'from'),
    
    # FINANCES - ASSURANCES
    ('matmut', 'FINANCES/ASSURANCES/Matmut', 'from'),
    ('assurance', 'FINANCES/ASSURANCES', 'subject'),
    
    # PRO
    ('capgemini', 'PRO/ENTREPRISES/Capgemini', 'from'),
    ('cheops', 'PRO/ENTREPRISES/Cheops', 'from'),
    ('pole-emploi', 'PRO/RECHERCHE_EMPLOI/Pole_Emploi', 'from'),
    ('futuring', 'PRO/FUTURING_LAB', 'any'),
    ('marty', 'PRO/FUTURING_LAB/Projets', 'subject'),
    
    # ACHATS
    ('amazon', 'ACHATS/MARKETPLACES/Amazon', 'from'),
    ('ebay', 'ACHATS/MARKETPLACES/Ebay', 'from'),
    ('cdiscount', 'ACHATS/MARKETPLACES/Cdiscount', 'from'),
    ('leboncoin', 'ACHATS/SECONDE_MAIN/Leboncoin', 'from'),
    ('vinted', 'ACHATS/SECONDE_MAIN/Vinted', 'from'),
    
    # VEHICULES - MOTOS
    ('yamaha', 'VEHICULES/MOTOS/Route/Yamaha', 'any'),
    ('mt-09', 'VEHICULES/MOTOS/Route/Yamaha/MT09', 'subject'),
    ('mt09', 'VEHICULES/MOTOS/Route/Yamaha/MT09', 'subject'),
    ('xsr900', 'VEHICULES/MOTOS/Route/Yamaha/XSR900', 'subject'),
    ('ffm', 'VEHICULES/MOTOS/FFM', 'from'),
    ('moto', 'VEHICULES/MOTOS', 'subject'),
    
    # VEHICULES - AUTO
    ('dacia', 'VEHICULES/AUTO/Dacia_Duster', 'any'),
    ('duster', 'VEHICULES/AUTO/Dacia_Duster', 'subject'),
    
    # VOYAGES
    ('sncf', 'VOYAGES/TRANSPORT/SNCF', 'from'),
    ('easyjet', 'VOYAGES/TRANSPORT/Vols/Easyjet', 'from'),
    ('booking', 'VOYAGES/HEBERGEMENTS', 'from'),
    
    # MULTIMEDIA
    ('netflix', 'MULTIMEDIA/STREAMING', 'from'),
    ('canal+', 'MULTIMEDIA/TV/Canal', 'from'),
    ('playstation', 'MULTIMEDIA/GAMING/Consoles/PlayStation', 'from'),
    
    # AI_OUTID
    ('openai', 'AI_OUTID/OUTILS', 'from'),
    ('midjourney', 'AI_OUTID/OUTILS/Images', 'from'),
    ('hostinger', 'AI_OUTID/SERVEURS/Hostinger', 'from'),
    ('n8n', 'AI_OUTID/N8N', 'any'),
    
    # FAMILLE
    ('axel', 'FAMILLE/ENFANTS/Axel', 'any'),
    ('loann', 'FAMILLE/ENFANTS/Loann', 'any'),
    ('maeva', 'FAMILLE/ENFANTS/Maeva', 'any'),
]

def get_label_id_map(service):
    """Récupère le mapping nom_label → id_label"""
    
    print("📋 Récupération des labels Gmail...")
    results = service.users().labels().list(userId='me').execute()
    labels = results.get('labels', [])
    
    label_map = {}
    for label in labels:
        label_map[label['name']] = label['id']
    
    print(f"✅ {len(label_map)} labels trouvés\n")
    return label_map

def classify_email(sender, subject, snippet):
    """Classifie un email selon les règles"""
    
    matched_labels = []
    
    # Normaliser
    sender = sender.lower() if sender else ''
    subject = subject.lower() if subject else ''
    snippet = snippet.lower() if snippet else ''
    
    for pattern, label, search_type in CLASSIFICATION_RULES:
        pattern_lower = pattern.lower()
        
        if search_type == 'from' and pattern_lower in sender:
            matched_labels.append(label)
        elif search_type == 'subject' and pattern_lower in subject:
            matched_labels.append(label)
        elif search_type == 'any':
            if pattern_lower in sender or pattern_lower in subject or pattern_lower in snippet:
                matched_labels.append(label)
    
    return matched_labels

def classify_all_emails(limit=None):
    """Classifie tous les emails"""
    
    print("=" * 70)
    print("🚨 CLASSIFICATION INTELLIGENTE DES EMAILS")
    print("=" * 70)
    print()
    
    # Authentification
    print("🔐 Authentification Gmail...")
    service = get_gmail_service()
    
    # Récupérer les labels
    label_map = get_label_id_map(service)
    
    # Demander confirmation
    if limit:
        print(f"⚠️  Mode TEST : Classification des {limit} premiers emails")
    else:
        print(f"⚠️  ATTENTION : Classification de TOUS les emails!")
    
    response = input("\n   Continuer ? (OUI pour confirmer) : ")
    
    if response != "OUI":
        print("\n❌ Classification annulée")
        return
    
    # Récupérer les emails
    print("\n📧 Récupération des emails Gmail...")
    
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
    
    print(f"\n✅ {len(all_message_ids)} emails à classifier\n")
    
    # Classifier chaque email
    classified = 0
    skipped = 0
    errors = 0
    label_stats = {}
    
    print("🔧 Classification en cours...\n")
    
    for i, message_id in enumerate(all_message_ids, 1):
        try:
            # Récupérer l'email
            message = service.users().messages().get(
                userId='me',
                id=message_id,
                format='metadata',
                metadataHeaders=['Subject', 'From']
            ).execute()
            
            # Extraire infos
            headers = message.get('payload', {}).get('headers', [])
            sender = next((h['value'] for h in headers if h['name'] == 'From'), '')
            subject = next((h['value'] for h in headers if h['name'] == 'Subject'), '')
            snippet = message.get('snippet', '')
            
            # Classifier
            matched_labels = classify_email(sender, subject, snippet)
            
            if matched_labels:
                # Convertir noms → IDs
                label_ids = []
                for label_name in matched_labels:
                    if label_name in label_map:
                        label_ids.append(label_map[label_name])
                        # Stats
                        label_stats[label_name] = label_stats.get(label_name, 0) + 1
                
                if label_ids:
                    # Appliquer les labels
                    service.users().messages().modify(
                        userId='me',
                        id=message_id,
                        body={'addLabelIds': label_ids}
                    ).execute()
                    
                    classified += 1
                    
                    # Afficher progression
                    if classified % 20 == 0:
                        print(f"✅ {classified}/{len(all_message_ids)} emails classifiés...")
                else:
                    skipped += 1
            else:
                skipped += 1
            
            # Pause
            time.sleep(0.05)
            
        except HttpError as error:
            errors += 1
            if errors <= 5:
                print(f"❌ Erreur pour email {message_id}: {error}")
    
    # Résumé
    print("\n" + "=" * 70)
    print("📊 RÉSUMÉ DE LA CLASSIFICATION")
    print("=" * 70)
    print(f"✅ Emails classifiés : {classified}")
    print(f"⏭️  Emails ignorés    : {skipped}")
    print(f"❌ Erreurs           : {errors}")
    print(f"📊 Total traité      : {len(all_message_ids)}")
    print("=" * 70)
    
    if label_stats:
        print("\n📊 STATISTIQUES PAR LABEL:")
        print("=" * 70)
        for label, count in sorted(label_stats.items(), key=lambda x: -x[1])[:20]:
            print(f"   {label}: {count} emails")
        print("=" * 70)
    
    if classified > 0:
        print("\n✅ CLASSIFICATION TERMINÉE!\n")
        print("🌐 Vérifiez dans Gmail que vos emails sont classifiés\n")

if __name__ == "__main__":
    import sys
    
    print("\n🎯 CHOISISSEZ LE MODE:\n")
    print("   1. MODE TEST (100 premiers emails)")
    print("   2. MODE MOYEN (1000 premiers emails)")
    print("   3. MODE COMPLET (tous les emails)\n")
    
    choice = input("Votre choix (1, 2 ou 3) : ")
    
    limit = None
    if choice == "1":
        limit = 100
        print("\n✅ Mode TEST activé (100 emails)\n")
    elif choice == "2":
        limit = 1000
        print("\n✅ Mode MOYEN activé (1000 emails)\n")
    elif choice == "3":
        limit = None
        print("\n✅ Mode COMPLET activé (tous les emails)\n")
    else:
        print("❌ Choix invalide")
        input("\nAppuyez sur Entrée pour quitter...")
        sys.exit(1)
    
    try:
        classify_all_emails(limit=limit)
    except KeyboardInterrupt:
        print("\n\n❌ Classification interrompue par l'utilisateur")
    except Exception as e:
        print(f"\n❌ Erreur inattendue : {e}")
        import traceback
        traceback.print_exc()
    
    input("\nAppuyez sur Entrée pour quitter...")
