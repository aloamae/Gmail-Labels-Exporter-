# -*- coding: utf-8 -*-
"""
CLASSIFICATION FINALE - BASÉE SUR LES 216 LABELS RÉELS
Utilise exactement les labels de "Libellé Gmail.md"
"""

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

# ============================================================================
# RÈGLES DE CLASSIFICATION BASÉES SUR LES 216 LABELS RÉELS
# Format: (motif, label_exact, type_recherche)
# ============================================================================

CLASSIFICATION_RULES = [
    
    # ========================================================================
    # AI_OUTID (28 labels)
    # ========================================================================
    ('freelance', 'AI_OUTID/ENTREPRISE/Freelance', 'subject'),
    ('auto-entrepreneur', 'AI_OUTID/ENTREPRISE/Freelance', 'any'),
    
    ('bootcamp', 'AI_OUTID/FORMATION/Bootcamps', 'any'),
    ('masterclass', 'AI_OUTID/FORMATION/Masterclass', 'any'),
    ('mentorat', 'AI_OUTID/FORMATION/Mentorat', 'any'),
    ('cpf', 'AI_OUTID/FORMATION/CPF', 'subject'),
    
    ('kindle', 'AI_OUTID/KDP', 'any'),
    ('kdp', 'AI_OUTID/KDP/Outils', 'any'),
    
    ('n8n', 'AI_OUTID/N8N', 'any'),
    ('licence n8n', 'AI_OUTID/N8N/Licence', 'any'),
    
    ('midjourney', 'AI_OUTID/OUTILS/Images', 'any'),
    ('dall-e', 'AI_OUTID/OUTILS/Images', 'any'),
    ('suno', 'AI_OUTID/OUTILS/Musique', 'any'),
    ('gamma', 'AI_OUTID/OUTILS/Presentations', 'any'),
    ('runway', 'AI_OUTID/OUTILS/Videos', 'any'),
    
    ('figma', 'AI_OUTID/PROJETS/Figma', 'any'),
    ('langgraph', 'AI_OUTID/PROJETS/Langgraph_RAG', 'any'),
    ('llama', 'AI_OUTID/PROJETS/Llama', 'subject'),
    ('obsidian', 'AI_OUTID/PROJETS/Obsidian', 'any'),
    ('taaft', 'AI_OUTID/PROJETS/TAAFT', 'any'),
    ('telegram', 'AI_OUTID/PROJETS/Telegram', 'subject'),
    
    ('1minai', 'AI_OUTID/SERVEURS/1minAI', 'from'),
    ('hostinger', 'AI_OUTID/SERVEURS/Hostinger', 'from'),
    
    # ========================================================================
    # PRO (30 labels)
    # ========================================================================
    ('capgemini', 'PRO/ENTREPRISES/Capgemini', 'from'),
    ('cheops', 'PRO/ENTREPRISES/Cheops', 'from'),
    ('b2si', 'PRO/ENTREPRISES/B2SI', 'from'),
    ('sogeti', 'PRO/ENTREPRISES/Sogeti', 'from'),
    ('kutralam', 'PRO/ENTREPRISES/Kutralam', 'from'),
    
    ('afib', 'PRO/FORMATIONS/AFIB', 'from'),
    ('avolys', 'PRO/FORMATIONS/Avolys', 'from'),
    ('mcse', 'PRO/FORMATIONS/Certifications/MCSE', 'subject'),
    
    ('urssaf', 'PRO/FREELANCE/Autoentrepreneur', 'from'),
    
    ('futuring', 'PRO/FUTURING_LAB', 'any'),
    ('mariolab', 'PRO/FUTURING_LAB/Projets', 'any'),
    ('marty', 'PRO/FUTURING_LAB/Projets', 'any'),
    ('module vote', 'PRO/FUTURING_LAB/Projets', 'subject'),
    ('thinktank', 'PRO/FUTURING_LAB/ThinkTank', 'any'),
    ('prototypage', 'PRO/FUTURING_LAB/Prototypage', 'subject'),
    
    ('pole emploi', 'PRO/RECHERCHE_EMPLOI/Pole_Emploi', 'from'),
    ('pôle emploi', 'PRO/RECHERCHE_EMPLOI/Pole_Emploi', 'from'),
    ('candidature', 'PRO/RECHERCHE_EMPLOI/CV', 'subject'),
    
    # ========================================================================
    # FAMILLE (58 labels)
    # ========================================================================
    ('christelle', 'FAMILLE/AMIS/Christelle', 'any'),
    ('sandrine', 'FAMILLE/AMIS/Sandrine', 'any'),
    ('karine', 'FAMILLE/AMIS/Karine', 'any'),
    ('anne', 'FAMILLE/AMIS/Anne', 'from'),
    ('elsa', 'FAMILLE/AMIS/Elsa', 'any'),
    ('charlie', 'FAMILLE/AMIS/Charlie', 'any'),
    ('fred', 'FAMILLE/AMIS/Fred', 'from'),
    
    ('axel', 'FAMILLE/ENFANTS/Axel', 'any'),
    ('axel dj', 'FAMILLE/ENFANTS/Axel/DJ', 'any'),
    ('scolarité axel', 'FAMILLE/ENFANTS/Axel/Scolarite', 'any'),
    
    ('loann', 'FAMILLE/ENFANTS/Loann', 'any'),
    ('bts loann', 'FAMILLE/ENFANTS/Loann/BTS', 'any'),
    ('londres', 'FAMILLE/ENFANTS/Loann/Londres', 'any'),
    ('iphone loann', 'FAMILLE/ENFANTS/Loann/iPhone', 'any'),
    
    ('maeva', 'FAMILLE/ENFANTS/Maeva', 'any'),
    ('appartement maeva', 'FAMILLE/ENFANTS/Maeva/Appartement', 'any'),
    ('ipad maeva', 'FAMILLE/ENFANTS/Maeva/iPad', 'any'),
    
    ('cartier', 'FAMILLE/FAMILLE_ELARGIE/Cartier', 'any'),
    ('photos famille', 'FAMILLE/FAMILLE_ELARGIE/Photos', 'subject'),
    ('anniversaire', 'FAMILLE/FAMILLE_ELARGIE/Evenements/Anniversaires', 'subject'),
    ('noël', 'FAMILLE/FAMILLE_ELARGIE/Evenements/Noel', 'any'),
    ('noel', 'FAMILLE/FAMILLE_ELARGIE/Evenements/Noel', 'any'),
    ('cousinade', 'FAMILLE/FAMILLE_ELARGIE/Evenements/Cousinade', 'subject'),
    ('mariage', 'FAMILLE/FAMILLE_ELARGIE/Evenements/Mariages', 'subject'),
    
    ('maman', 'FAMILLE/PARENTS/Maman', 'any'),
    ('iphone maman', 'FAMILLE/PARENTS/Maman/iPhone', 'any'),
    ('papa', 'FAMILLE/PARENTS/Papa', 'any'),
    ('mamie', 'FAMILLE/PARENTS/Mamie', 'any'),
    
    # ========================================================================
    # FINANCES (36 labels)
    # ========================================================================
    ('boursorama', 'FINANCES/BANQUES/Boursorama', 'from'),
    ('lcl', 'FINANCES/BANQUES/LCL', 'from'),
    ('credit mutuel', 'FINANCES/BANQUES/Credit_Mutuel', 'from'),
    ('crédit mutuel', 'FINANCES/BANQUES/Credit_Mutuel', 'from'),
    ('paypal', 'FINANCES/BANQUES/Paypal', 'from'),
    
    ('oney', 'FINANCES/CREDITS/Oney', 'from'),
    ('sofinco', 'FINANCES/CREDITS/Sofinco', 'from'),
    
    ('matmut', 'FINANCES/ASSURANCES/Matmut', 'from'),
    ('mutuelle', 'FINANCES/ASSURANCES/Mutuelle', 'subject'),
    ('assurance vie', 'FINANCES/ASSURANCES/Vie', 'subject'),
    ('sinistre', 'FINANCES/ASSURANCES/Sinistres', 'subject'),
    
    ('impots.gouv', 'FINANCES/IMPOTS/Impots_Gouv', 'from'),
    ('impôts.gouv', 'FINANCES/IMPOTS/Impots_Gouv', 'from'),
    
    ('retraite', 'FINANCES/RETRAITE', 'subject'),
    ('agirc', 'FINANCES/RETRAITE', 'from'),
    ('arrco', 'FINANCES/RETRAITE', 'from'),
    
    ('edf.fr', 'FINANCES/UTILITIES/Energie/EDF', 'from'),
    ('enedis', 'FINANCES/UTILITIES/Energie/ERDF', 'from'),
    ('erdf', 'FINANCES/UTILITIES/Energie/ERDF', 'from'),
    ('gaz', 'FINANCES/UTILITIES/Energie/Gaz_Enedis', 'subject'),
    
    ('free.fr', 'FINANCES/UTILITIES/Telecom/Internet/Free', 'from'),
    ('fibre', 'FINANCES/UTILITIES/Telecom/Internet/Fibre', 'subject'),
    
    ('bouygues', 'FINANCES/UTILITIES/Telecom/Mobile/Bouygues', 'from'),
    ('bouyguestelecom', 'FINANCES/UTILITIES/Telecom/Mobile/Bouygues', 'from'),
    ('freemobile', 'FINANCES/UTILITIES/Telecom/Mobile/Free_Mobile', 'from'),
    ('sfr', 'FINANCES/UTILITIES/Telecom/Mobile/SFR', 'from'),
    ('sosh', 'FINANCES/UTILITIES/Telecom/Mobile/Sosh', 'from'),
    
    ('cpf', 'FINANCES/AIDE/CPF', 'subject'),
    ('edenred', 'FINANCES/AIDE/Edenred', 'from'),
    
    # ========================================================================
    # LOISIRS (6 labels)
    # ========================================================================
    ('ski', 'LOISIRS/SPORTS/Hiver', 'subject'),
    ('ski rando', 'LOISIRS/SPORTS/Hiver/Ski_Rando', 'any'),
    ('cauterets', 'LOISIRS/SPORTS/Hiver/Ski_Cauterets', 'any'),
    ('location ski', 'LOISIRS/SPORTS/Hiver/Achats_Location', 'subject'),
    
    # ========================================================================
    # MAISON (38 labels)
    # ========================================================================
    ('jeedom', 'MAISON/DOMOTIQUE/Jeedom', 'any'),
    ('home assistant', 'MAISON/DOMOTIQUE/Home_Assistant', 'any'),
    
    ('panneau solaire', 'MAISON/ENERGIE/Panneaux_Solaires', 'any'),
    ('photovoltaïque', 'MAISON/ENERGIE/Panneaux_Solaires', 'any'),
    ('solaire', 'MAISON/ENERGIE/Panneaux_Solaires', 'subject'),
    
    ('bricolage', 'MAISON/ENTRETIEN/Bricolage', 'subject'),
    ('leroy merlin', 'MAISON/ENTRETIEN/Bricolage', 'from'),
    ('castorama', 'MAISON/ENTRETIEN/Bricolage', 'from'),
    ('nettoyage', 'MAISON/ENTRETIEN/Nettoyage', 'subject'),
    
    ('cave à vin', 'MAISON/EQUIPEMENTS/Cave_Vin', 'any'),
    ('chaudière', 'MAISON/EQUIPEMENTS/Chaudiere', 'any'),
    ('climatisation', 'MAISON/EQUIPEMENTS/Clim', 'any'),
    ('piscine', 'MAISON/EQUIPEMENTS/Piscine', 'subject'),
    ('volet', 'MAISON/EQUIPEMENTS/Volets', 'subject'),
    
    ('gazon', 'MAISON/JARDIN/Gazon_Synthetique', 'any'),
    ('plantes', 'MAISON/JARDIN/Plantes', 'subject'),
    ('jardin', 'MAISON/JARDIN/Plantes', 'subject'),
    ('portail', 'MAISON/JARDIN/Portail', 'subject'),
    
    ('travaux', 'MAISON/TRAVAUX', 'subject'),
    ('abri garage', 'MAISON/TRAVAUX/Abri_Garage', 'any'),
    ('clôture', 'MAISON/TRAVAUX/Cloture', 'subject'),
    ('combles', 'MAISON/TRAVAUX/Combles', 'subject'),
    ('cuisine', 'MAISON/TRAVAUX/Cuisine', 'subject'),
    ('fenêtre', 'MAISON/TRAVAUX/Fenetres', 'subject'),
    ('murette', 'MAISON/TRAVAUX/Murette', 'subject'),
    ('velux', 'MAISON/TRAVAUX/Velux', 'any'),
    
    # ========================================================================
    # MUSIQUE (24 labels)
    # ========================================================================
    ('marcus miller', 'MUSIQUE/ARTISTES/Marcus_Miller', 'any'),
    ('reggae', 'MUSIQUE/ARTISTES/Reggae_Sunska', 'any'),
    ('laurent', 'MUSIQUE/ARTISTES/Laurent', 'from'),
    
    ('ecole musique', 'MUSIQUE/FORMATION/Ecole_Musique', 'any'),
    ('solfège', 'MUSIQUE/FORMATION/Solfege', 'subject'),
    
    ('fivefallsmusic', 'MUSIQUE/GROUPES/FiveFallsMusic', 'any'),
    ('musiscene', 'MUSIQUE/GROUPES/MusisScene_2016', 'any'),
    
    ('basse', 'MUSIQUE/INSTRUMENTS/Basse', 'subject'),
    ('thomann', 'MUSIQUE/INSTRUMENTS/Basse/Matos', 'from'),
    ('woodbrass', 'MUSIQUE/INSTRUMENTS/Basse/Matos', 'from'),
    ('ampli', 'MUSIQUE/INSTRUMENTS/Amplis', 'subject'),
    ('clavier midi', 'MUSIQUE/INSTRUMENTS/Clavier_MIDI', 'any'),
    ('guitare', 'MUSIQUE/INSTRUMENTS/Guitare', 'subject'),
    ('harmonica', 'MUSIQUE/INSTRUMENTS/Harmonica', 'subject'),
    ('piano', 'MUSIQUE/INSTRUMENTS/Piano', 'subject'),
    
    ('home studio', 'MUSIQUE/STUDIO/Home_Studio', 'any'),
    ('enregistrement', 'MUSIQUE/STUDIO/Chansons', 'subject'),
    
    # ========================================================================
    # VEHICULES (32 labels)
    # ========================================================================
    ('dacia', 'VEHICULES/AUTO/Dacia_Duster', 'any'),
    ('duster', 'VEHICULES/AUTO/Dacia_Duster', 'any'),
    ('peugeot 307', 'VEHICULES/AUTO/Peugeot_307', 'any'),
    ('fiat punto', 'VEHICULES/AUTO/Fiat_Punto', 'any'),
    ('safrane', 'VEHICULES/AUTO/Safrane', 'any'),
    
    ('axel moto', 'VEHICULES/ENFANTS/Axel_Moto', 'any'),
    
    ('moto', 'VEHICULES/MOTOS', 'subject'),
    ('motoblouz', 'VEHICULES/MOTOS/Accessoires', 'from'),
    ('dafy', 'VEHICULES/MOTOS/Accessoires', 'from'),
    ('assurance moto', 'VEHICULES/MOTOS/Assurance', 'subject'),
    ('circuit', 'VEHICULES/MOTOS/Circuits', 'subject'),
    
    ('enduro', 'VEHICULES/MOTOS/Enduro', 'subject'),
    ('gpx', 'VEHICULES/MOTOS/Enduro/GPX', 'any'),
    ('stage moto', 'VEHICULES/MOTOS/Enduro/Stages', 'subject'),
    
    ('ffm', 'VEHICULES/MOTOS/FFM', 'from'),
    
    ('yamaha', 'VEHICULES/MOTOS/Route/Yamaha', 'any'),
    ('mt-09', 'VEHICULES/MOTOS/Route/Yamaha/MT09', 'any'),
    ('mt09', 'VEHICULES/MOTOS/Route/Yamaha/MT09', 'any'),
    ('xsr900', 'VEHICULES/MOTOS/Route/Yamaha/XSR900', 'any'),
    ('tracer 900', 'VEHICULES/MOTOS/Route/Yamaha/Tracer900', 'any'),
    
    ('sortie moto', 'VEHICULES/MOTOS/Sorties', 'subject'),
    
    ('camion', 'VEHICULES/UTILITAIRES/Camion', 'subject'),
    ('fourgon', 'VEHICULES/UTILITAIRES/Camion/Amenagement', 'any'),
    ('remorque', 'VEHICULES/UTILITAIRES/Remorques', 'subject'),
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
    
    return list(set(matched_labels))

def classify_all_emails(limit=None, verbose=False):
    """Classifie tous les emails"""
    
    print("=" * 70)
    print("🚀 CLASSIFICATION FINALE - 216 LABELS RÉELS")
    print(f"   {len(CLASSIFICATION_RULES)} règles de classification")
    print("=" * 70)
    print()
    
    # Authentification
    print("🔐 Authentification Gmail...")
    service = get_gmail_service()
    
    # Récupérer les labels
    label_map = get_label_id_map(service)
    
    # Demander confirmation
    if limit:
        print(f"📊 Mode: {limit} premiers emails")
    else:
        print(f"📊 Mode: TOUS les emails")
    
    response = input("\n   Continuer ? (OUI pour confirmer) : ")
    
    if response != "OUI":
        print("\n❌ Classification annulée")
        return
    
    # Récupérer les emails
    print("\n📧 Récupération des emails...")
    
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
                        label_stats[label_name] = label_stats.get(label_name, 0) + 1
                
                if label_ids:
                    # Appliquer les labels
                    service.users().messages().modify(
                        userId='me',
                        id=message_id,
                        body={'addLabelIds': label_ids}
                    ).execute()
                    
                    classified += 1
                    
                    if classified % 50 == 0:
                        print(f"✅ {classified} emails classifiés...")
                else:
                    skipped += 1
            else:
                skipped += 1
            
            # Pause
            time.sleep(0.05)
            
        except HttpError as error:
            errors += 1
            if errors <= 5:
                print(f"❌ Erreur : {error}")
    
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
        print("\n📊 TOP 30 LABELS UTILISÉS:")
        print("=" * 70)
        for label, count in sorted(label_stats.items(), key=lambda x: -x[1])[:30]:
            print(f"   {label}: {count} emails")
        print("=" * 70)
    
    if classified > 0:
        print("\n✅ CLASSIFICATION TERMINÉE!\n")

if __name__ == "__main__":
    import sys
    
    print("\n🎯 CHOISISSEZ LE MODE:\n")
    print("   1. TEST (100 emails)")
    print("   2. MOYEN (1000 emails)")
    print("   3. COMPLET (tous les emails)\n")
    
    choice = input("Votre choix (1, 2 ou 3) : ")
    
    if choice == "1":
        limit = 100
    elif choice == "2":
        limit = 1000
    elif choice == "3":
        limit = None
    else:
        print("❌ Choix invalide")
        input("\nAppuyez sur Entrée pour quitter...")
        sys.exit(1)
    
    try:
        classify_all_emails(limit=limit)
    except KeyboardInterrupt:
        print("\n\n❌ Classification interrompue")
    except Exception as e:
        print(f"\n❌ Erreur : {e}")
        import traceback
        traceback.print_exc()
    
    input("\nAppuyez sur Entrée pour quitter...")
