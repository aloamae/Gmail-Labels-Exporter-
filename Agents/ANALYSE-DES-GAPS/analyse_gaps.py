# -*- coding: utf-8 -*-
"""
ANALYSE DES GAPS - Identifier les patterns des emails non classifiés
Analyse les 21,473 emails restants pour améliorer la classification
"""

import pickle
import os
from pathlib import Path
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from collections import Counter
import re
import json

SCOPES = ['https://www.googleapis.com/auth/gmail.readonly']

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

def extract_domain(email):
    """Extrait le domaine d'une adresse email"""
    match = re.search(r'@([\w\.-]+)', email)
    return match.group(1) if match else None

def analyze_unclassified_emails(sample_size=1000):
    """Analyse les emails non classifiés"""
    
    print("=" * 70)
    print("🔍 ANALYSE DES GAPS - EMAILS NON CLASSIFIÉS")
    print("=" * 70)
    print()
    
    # Authentification
    print("🔐 Authentification Gmail...")
    service = get_gmail_service()
    
    # Récupérer tous les labels utilisateur
    print("📋 Récupération des labels...")
    results = service.users().labels().list(userId='me').execute()
    all_labels = results.get('labels', [])
    
    user_label_ids = {
        label['id']: label['name'] 
        for label in all_labels 
        if label['type'] == 'user'
    }
    
    print(f"✅ {len(user_label_ids)} labels utilisateur trouvés\n")
    
    # Récupérer tous les emails
    print(f"📧 Récupération des emails (échantillon de {sample_size})...")
    
    all_message_ids = []
    page_token = None
    
    while len(all_message_ids) < sample_size * 2:  # On prend plus pour filtrer
        results = service.users().messages().list(
            userId='me',
            maxResults=500,
            pageToken=page_token
        ).execute()
        
        messages = results.get('messages', [])
        all_message_ids.extend([msg['id'] for msg in messages])
        
        print(f"   {len(all_message_ids)} emails récupérés...")
        
        page_token = results.get('nextPageToken')
        if not page_token:
            break
    
    # Analyser chaque email
    print(f"\n🔧 Analyse des emails non classifiés...\n")
    
    unclassified_domains = Counter()
    unclassified_senders = Counter()
    unclassified_keywords = Counter()
    unclassified_examples = []
    
    classified_count = 0
    unclassified_count = 0
    
    for i, message_id in enumerate(all_message_ids[:sample_size * 2], 1):
        if unclassified_count >= sample_size:
            break
        
        try:
            # Récupérer l'email
            message = service.users().messages().get(
                userId='me',
                id=message_id,
                format='metadata',
                metadataHeaders=['Subject', 'From']
            ).execute()
            
            # Vérifier s'il a des labels utilisateur
            label_ids = message.get('labelIds', [])
            has_user_label = any(lid in user_label_ids for lid in label_ids)
            
            if has_user_label:
                classified_count += 1
                continue
            
            # Email non classifié - analyser
            unclassified_count += 1
            
            headers = message.get('payload', {}).get('headers', [])
            sender = next((h['value'] for h in headers if h['name'] == 'From'), '')
            subject = next((h['value'] for h in headers if h['name'] == 'Subject'), '')
            
            # Extraire domaine
            domain = extract_domain(sender)
            if domain:
                unclassified_domains[domain] += 1
            
            # Expéditeur complet
            unclassified_senders[sender] += 1
            
            # Mots-clés du sujet (min 4 caractères)
            words = re.findall(r'\b\w{4,}\b', subject.lower())
            for word in words[:5]:  # Max 5 mots par sujet
                unclassified_keywords[word] += 1
            
            # Garder des exemples
            if len(unclassified_examples) < 50:
                unclassified_examples.append({
                    'from': sender[:60],
                    'subject': subject[:80],
                    'domain': domain
                })
            
            # Afficher progression
            if unclassified_count % 100 == 0:
                print(f"   {unclassified_count}/{sample_size} emails non classifiés analysés...")
        
        except HttpError as error:
            continue
    
    # Générer le rapport
    print("\n" + "=" * 70)
    print("📊 RAPPORT D'ANALYSE DES GAPS")
    print("=" * 70)
    print(f"\n📈 Statistiques globales:")
    print(f"   • Emails classifiés trouvés : {classified_count}")
    print(f"   • Emails NON classifiés analysés : {unclassified_count}")
    print(f"   • Pourcentage estimé : {(unclassified_count / (classified_count + unclassified_count)) * 100:.1f}%")
    
    # TOP DOMAINES
    print("\n" + "=" * 70)
    print("🌐 TOP 30 DOMAINES NON CLASSIFIÉS")
    print("=" * 70)
    for domain, count in unclassified_domains.most_common(30):
        print(f"   {count:4d} emails | {domain}")
    
    # TOP EXPÉDITEURS
    print("\n" + "=" * 70)
    print("📧 TOP 30 EXPÉDITEURS NON CLASSIFIÉS")
    print("=" * 70)
    for sender, count in unclassified_senders.most_common(30):
        print(f"   {count:4d} emails | {sender[:60]}")
    
    # TOP MOTS-CLÉS
    print("\n" + "=" * 70)
    print("🔤 TOP 50 MOTS-CLÉS DANS LES SUJETS")
    print("=" * 70)
    for keyword, count in unclassified_keywords.most_common(50):
        if len(keyword) > 3:  # Ignorer mots trop courts
            print(f"   {count:4d} × {keyword}")
    
    # EXEMPLES
    print("\n" + "=" * 70)
    print("📮 EXEMPLES D'EMAILS NON CLASSIFIÉS (20 premiers)")
    print("=" * 70)
    for i, example in enumerate(unclassified_examples[:20], 1):
        print(f"\n{i}. De: {example['from']}")
        print(f"   Sujet: {example['subject']}")
        print(f"   Domaine: {example['domain']}")
    
    # Sauvegarder les résultats
    report = {
        'statistics': {
            'classified': classified_count,
            'unclassified': unclassified_count,
            'percentage_unclassified': (unclassified_count / (classified_count + unclassified_count)) * 100
        },
        'top_domains': dict(unclassified_domains.most_common(50)),
        'top_senders': dict(unclassified_senders.most_common(50)),
        'top_keywords': dict(unclassified_keywords.most_common(100)),
        'examples': unclassified_examples[:100]
    }
    
    # Create output directory
    output_dir = REPO_ROOT / "mcp-hub" / "agents" / "gap_analyzer" / "output"
    output_dir.mkdir(parents=True, exist_ok=True)

    # Save JSON report
    json_report_path = output_dir / 'analyse_gaps_report.json'
    with open(json_report_path, 'w', encoding='utf-8') as f:
        json.dump(report, f, indent=2, ensure_ascii=False)
    
    # Generate gap_report.md
    with open(output_dir / 'gap_report.md', 'w', encoding='utf-8') as f:
        f.write("# Rapport d'analyse des Gaps\n\n")
        f.write(f"**Statistiques globales:**\n")
        f.write(f"  - Emails classifiés trouvés : {report['statistics']['classified']}\n")
        f.write(f"  - Emails NON classifiés analysés : {report['statistics']['unclassified']}\n")
        f.write(f"  - Pourcentage estimé : {report['statistics']['percentage_unclassified']:.1f}%\n\n")

        f.write("## Top 30 Domaines non classifiés\n")
        for domain, count in report['top_domains'].items():
            f.write(f"- {count} emails | {domain}\n")
        f.write("\n")

        f.write("## Top 30 Expéditeurs non classifiés\n")
        for sender, count in report['top_senders'].items():
            f.write(f"- {count} emails | {sender}\n")
        f.write("\n")

        f.write("## Top 50 Mots-clés dans les sujets\n")
        for keyword, count in report['top_keywords'].items():
            f.write(f"- {count} x {keyword}\n")
        f.write("\n")

        f.write("## Exemples d'emails non classifiés\n")
        for i, example in enumerate(report['examples'][:20], 1):
            f.write(f"\n{i}. De: {example['from']}\n")
            f.write(f"   Sujet: {example['subject']}\n")
            f.write(f"   Domaine: {example['domain']}\n")

    # Generate decisions_required.md (placeholder for now)
    with open(output_dir / 'decisions_required.md', 'w', encoding='utf-8') as f:
        f.write("# Décisions Requises suite à l'Analyse des Gaps\n\n")
        f.write("Ce document contient les points de décision identifiés à partir du rapport d'analyse des gaps.\n")
        f.write("Veuillez consulter `gap_report.md` pour les détails de l'analyse.\n")
    
    print("\n" + "=" * 70)
    print("💾 RAPPORTS SAUVEGARDÉS")
    print("=" * 70)
    print(f"   📄 Fichier JSON: {json_report_path}")
    print(f"   📄 Fichier Markdown: {output_dir / 'gap_report.md'}")
    print(f"   📄 Fichier Décisions: {output_dir / 'decisions_required.md'}")
    print("\n✅ ANALYSE TERMINÉE!\n")
    
    return report

if __name__ == "__main__":
    import sys
    
    # Define REPO_ROOT for use in this script as well
    REPO_ROOT = Path(__file__).resolve().parents[1].parents[0]

    print("\n🎯 ANALYSE DES GAPS - EMAILS NON CLASSIFIÉS\n")
    
    # Default sample size to 1000, no user interaction
    sample_size = 1000
    
    try:
        analyze_unclassified_emails(sample_size=sample_size)
    except KeyboardInterrupt:
        print("\n\n❌ Analyse interrompue")
    except Exception as e:
        print(f"\n❌ Erreur : {e}")
        import traceback
        traceback.print_exc()

