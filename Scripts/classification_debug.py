# -*- coding: utf-8 -*-
"""
CLASSIFICATION INTELLIGENTE - VERSION DEBUG
Avec gestion d'erreurs améliorée et mode verbose
"""

import pickle
import os
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
import time

# Scopes nécessaires - IMPORTANT : gmail.modify permet tout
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

# RÈGLES DE CLASSIFICATION (version réduite pour debug)
CLASSIFICATION_RULES = [
    # FAMILLE
    ('cartier', 'FAMILLE/FAMILLE_ELARGIE/Cartier', 'any'),
    ('noël', 'FAMILLE/FAMILLE_ELARGIE/Evenements/Noel', 'any'),
    ('noel', 'FAMILLE/FAMILLE_ELARGIE/Evenements/Noel', 'any'),
    ('fred', 'FAMILLE/AMIS/Fred', 'from'),
    ('axel', 'FAMILLE/ENFANTS/Axel', 'any'),
    
    # FINANCES
    ('bouygues', 'FINANCES/UTILITIES/Telecom/Mobile/Bouygues', 'from'),
    ('bouyguestelecom', 'FINANCES/UTILITIES/Telecom/Mobile/Bouygues', 'from'),
    ('retraite', 'FINANCES/RETRAITE', 'subject'),
    ('matmut', 'FINANCES/ASSURANCES/Matmut', 'from'),
    ('paypal', 'FINANCES/BANQUES/Paypal', 'from'),
    
    # MAISON
    ('nettoyage', 'MAISON/ENTRETIEN/Nettoyage', 'subject'),
    ('plantes', 'MAISON/JARDIN/Plantes', 'subject'),
    ('cuisine', 'MAISON/TRAVAUX/Cuisine', 'subject'),
    
    # AI_OUTID
    ('taaft', 'AI_OUTID/PROJETS/TAAFT', 'any'),
    ('freelance', 'AI_OUTID/ENTREPRISE/Freelance', 'subject'),
    
    # VEHICULES
    ('moto', 'VEHICULES/MOTOS', 'subject'),
    ('yamaha', 'VEHICULES/MOTOS/Route/Yamaha', 'any'),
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
    
    # Debug : afficher quelques labels
    user_labels = [l for l in label_map.keys() if '/' in l]
    print(f"📊 Exemples de labels utilisateur (premiers 10) :")
    for label in sorted(user_labels)[:10]:
        print(f"   - {label}")
    print()
    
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
    
    return list(set(matched_labels))

def classify_with_debug(limit=20, verbose=True):
    """Classification avec debug détaillé"""
    
    print("=" * 70)
    print("🔍 CLASSIFICATION MODE DEBUG")
    print(f"   {len(CLASSIFICATION_RULES)} règles | Mode verbose: {verbose}")
    print("=" * 70)
    print()
    
    # Authentification
    print("🔐 Authentification Gmail...")
    service = get_gmail_service()
    
    # Récupérer les labels
    label_map = get_label_id_map(service)
    
    # Récupérer les emails
    print(f"📧 Récupération de {limit} emails...")
    
    try:
        results = service.users().messages().list(
            userId='me',
            maxResults=limit
        ).execute()
        
        messages = results.get('messages', [])
        print(f"✅ {len(messages)} emails récupérés\n")
        
    except HttpError as error:
        print(f"❌ Erreur : {error}")
        return
    
    # Traiter chaque email
    classified = 0
    skipped = 0
    errors = 0
    error_details = []
    label_stats = {}
    
    print("🔧 Classification en cours...\n")
    print("-" * 70)
    
    for i, msg in enumerate(messages, 1):
        message_id = msg['id']
        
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
            
            if verbose:
                print(f"\n📧 Email {i}/{limit}")
                print(f"   De: {sender[:50]}")
                print(f"   Sujet: {subject[:50]}")
            
            # Classifier
            matched_labels = classify_email(sender, subject, snippet)
            
            if matched_labels:
                if verbose:
                    print(f"   🎯 Labels trouvés: {matched_labels}")
                
                # Convertir noms → IDs
                label_ids = []
                missing_labels = []
                
                for label_name in matched_labels:
                    if label_name in label_map:
                        label_ids.append(label_map[label_name])
                        label_stats[label_name] = label_stats.get(label_name, 0) + 1
                    else:
                        missing_labels.append(label_name)
                
                if missing_labels:
                    if verbose:
                        print(f"   ⚠️  Labels introuvables: {missing_labels}")
                
                if label_ids:
                    # Appliquer les labels
                    try:
                        service.users().messages().modify(
                            userId='me',
                            id=message_id,
                            body={'addLabelIds': label_ids}
                        ).execute()
                        
                        classified += 1
                        if verbose:
                            print(f"   ✅ Labels appliqués avec succès")
                        
                    except HttpError as error:
                        errors += 1
                        error_msg = str(error)
                        error_details.append({
                            'email': subject[:50],
                            'labels': matched_labels,
                            'error': error_msg[:100]
                        })
                        if verbose:
                            print(f"   ❌ Erreur application: {error_msg[:100]}")
                else:
                    skipped += 1
                    if verbose:
                        print(f"   ⏭️  Aucun label valide")
            else:
                skipped += 1
                if verbose:
                    print(f"   ⏭️  Aucun label trouvé")
            
            # Pause pour rate limiting
            time.sleep(0.1)
            
        except HttpError as error:
            errors += 1
            error_details.append({
                'email': message_id,
                'error': str(error)[:100]
            })
            if verbose:
                print(f"   ❌ Erreur récupération: {error}")
    
    # Résumé
    print("\n" + "=" * 70)
    print("📊 RÉSUMÉ DE LA CLASSIFICATION")
    print("=" * 70)
    print(f"✅ Emails classifiés : {classified}")
    print(f"⏭️  Emails ignorés    : {skipped}")
    print(f"❌ Erreurs           : {errors}")
    print(f"📊 Total traité      : {len(messages)}")
    print("=" * 70)
    
    if label_stats:
        print("\n📊 LABELS APPLIQUÉS:")
        print("=" * 70)
        for label, count in sorted(label_stats.items(), key=lambda x: -x[1]):
            print(f"   {label}: {count} emails")
        print("=" * 70)
    
    if error_details:
        print("\n❌ DÉTAIL DES ERREURS (5 premières):")
        print("=" * 70)
        for i, err in enumerate(error_details[:5], 1):
            print(f"\n{i}. Email: {err.get('email', err.get('labels', 'N/A'))}")
            print(f"   Erreur: {err['error']}")
        print("=" * 70)
    
    return classified, errors

if __name__ == "__main__":
    import sys
    
    print("\n🎯 MODE DEBUG - Classification avec détails\n")
    print("Options:")
    print("   1. TEST rapide (20 emails, verbose)")
    print("   2. TEST moyen (50 emails, verbose)")
    print("   3. TEST large (100 emails, silencieux)\n")
    
    choice = input("Votre choix (1, 2 ou 3) : ")
    
    if choice == "1":
        limit = 20
        verbose = True
    elif choice == "2":
        limit = 50
        verbose = True
    elif choice == "3":
        limit = 100
        verbose = False
    else:
        print("❌ Choix invalide")
        input("\nAppuyez sur Entrée pour quitter...")
        sys.exit(1)
    
    try:
        classify_with_debug(limit=limit, verbose=verbose)
    except KeyboardInterrupt:
        print("\n\n❌ Classification interrompue")
    except Exception as e:
        print(f"\n❌ Erreur inattendue : {e}")
        import traceback
        traceback.print_exc()
    
    input("\nAppuyez sur Entrée pour quitter...")
