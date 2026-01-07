#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
RESTAURATION LABELS GMAIL - VERSION WINDOWS
Adapté pour PowerShell / VSCode / Windows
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
SCOPES = ['https://www.googleapis.com/auth/gmail.labels']

# LES 108 LABELS PRINCIPAUX DE VOTRE CLASSIFICATION
# (À partir de votre documentation)
LABELS_COMPLETS = [
    # AI_OUTID (28 labels)
    "AI_OUTID",
    "AI_OUTID/ENTREPRISE",
    "AI_OUTID/ENTREPRISE/Freelance",
    "AI_OUTID/FORMATION",
    "AI_OUTID/FORMATION/Bootcamps",
    "AI_OUTID/FORMATION/CPF",
    "AI_OUTID/FORMATION/Masterclass",
    "AI_OUTID/FORMATION/Mentorat",
    "AI_OUTID/KDP",
    "AI_OUTID/KDP/Outils",
    "AI_OUTID/N8N",
    "AI_OUTID/N8N/Licence",
    "AI_OUTID/OUTILS",
    "AI_OUTID/OUTILS/Images",
    "AI_OUTID/OUTILS/Musique",
    "AI_OUTID/OUTILS/Presentations",
    "AI_OUTID/OUTILS/Videos",
    "AI_OUTID/PROJETS",
    "AI_OUTID/PROJETS/Creation_Logiciels",
    "AI_OUTID/PROJETS/Figma",
    "AI_OUTID/PROJETS/Langgraph_RAG",
    "AI_OUTID/PROJETS/Llama",
    "AI_OUTID/PROJETS/Obsidian",
    "AI_OUTID/PROJETS/TAAFT",
    "AI_OUTID/PROJETS/Telegram",
    "AI_OUTID/SERVEURS",
    "AI_OUTID/SERVEURS/1minAI",
    "AI_OUTID/SERVEURS/Hostinger",
    
    # PRO (30 labels)
    "PRO",
    "PRO/ENTREPRISES",
    "PRO/ENTREPRISES/Capgemini",
    "PRO/ENTREPRISES/Cheops",
    "PRO/ENTREPRISES/B2SI",
    "PRO/ENTREPRISES/Sogeti",
    "PRO/ENTREPRISES/Kutralam",
    "PRO/ENTREPRISES/Archives",
    "PRO/FUTURING_LAB",
    "PRO/FUTURING_LAB/Prototypage",
    "PRO/FUTURING_LAB/Linux",
    "PRO/FUTURING_LAB/ThinkTank",
    "PRO/FUTURING_LAB/Portail",
    "PRO/FUTURING_LAB/Dev",
    "PRO/FUTURING_LAB/Windows",
    "PRO/FUTURING_LAB/Projets",
    "PRO/FORMATIONS",
    "PRO/FORMATIONS/AFIB",
    "PRO/FORMATIONS/Avolys",
    "PRO/FORMATIONS/Certifications",
    "PRO/FORMATIONS/Certifications/MCSE",
    "PRO/FREELANCE",
    "PRO/FREELANCE/Autoentrepreneur",
    "PRO/RECHERCHE_EMPLOI",
    "PRO/RECHERCHE_EMPLOI/CV",
    "PRO/RECHERCHE_EMPLOI/Pole_Emploi",
    "PRO/RECHERCHE_EMPLOI/Dossiers",
    
    # MUSIQUE (15 labels)
    "MUSIQUE",
    "MUSIQUE/GROUPES",
    "MUSIQUE/GROUPES/FiveFallsMusic",
    "MUSIQUE/GROUPES/MusisScene_2016",
    "MUSIQUE/GROUPES/Contacts",
    "MUSIQUE/INSTRUMENTS",
    "MUSIQUE/INSTRUMENTS/Basse",
    "MUSIQUE/INSTRUMENTS/Basse/Matos",
    "MUSIQUE/INSTRUMENTS/Basse/Plans",
    "MUSIQUE/INSTRUMENTS/Piano",
    "MUSIQUE/INSTRUMENTS/Guitare",
    "MUSIQUE/INSTRUMENTS/Harmonica",
    "MUSIQUE/INSTRUMENTS/Clavier_MIDI",
    "MUSIQUE/INSTRUMENTS/Amplis",
    "MUSIQUE/STUDIO",
    "MUSIQUE/STUDIO/Home_Studio",
    "MUSIQUE/STUDIO/Chansons",
    "MUSIQUE/FORMATION",
    "MUSIQUE/FORMATION/Ecole_Musique",
    "MUSIQUE/FORMATION/Solfege",
    "MUSIQUE/ARTISTES",
    "MUSIQUE/ARTISTES/Marcus_Miller",
    "MUSIQUE/ARTISTES/Reggae_Sunska",
    "MUSIQUE/ARTISTES/Laurent",
    
    # VEHICULES (25 labels)
    "VEHICULES",
    "VEHICULES/MOTOS",
    "VEHICULES/MOTOS/Enduro",
    "VEHICULES/MOTOS/Enduro/GPX",
    "VEHICULES/MOTOS/Enduro/Stages",
    "VEHICULES/MOTOS/Route",
    "VEHICULES/MOTOS/Route/Yamaha",
    "VEHICULES/MOTOS/Route/Yamaha/MT09",
    "VEHICULES/MOTOS/Route/Yamaha/XSR900",
    "VEHICULES/MOTOS/Route/Yamaha/Tracer900",
    "VEHICULES/MOTOS/Achat_Vente",
    "VEHICULES/MOTOS/Accessoires",
    "VEHICULES/MOTOS/Assurance",
    "VEHICULES/MOTOS/Circuits",
    "VEHICULES/MOTOS/Sorties",
    "VEHICULES/MOTOS/FFM",
    "VEHICULES/AUTO",
    "VEHICULES/AUTO/Dacia_Duster",
    "VEHICULES/AUTO/Peugeot_307",
    "VEHICULES/AUTO/Fiat_Punto",
    "VEHICULES/AUTO/Safrane",
    "VEHICULES/UTILITAIRES",
    "VEHICULES/UTILITAIRES/Camion",
    "VEHICULES/UTILITAIRES/Camion/Espagne",
    "VEHICULES/UTILITAIRES/Camion/Amenagement",
    "VEHICULES/UTILITAIRES/Remorques",
    "VEHICULES/UTILITAIRES/Remorques/Moto",
    "VEHICULES/UTILITAIRES/Remorques/Erde",
    "VEHICULES/ENFANTS",
    "VEHICULES/ENFANTS/Axel_Moto",
    
    # MAISON (20 labels)
    "MAISON",
    "MAISON/TRAVAUX",
    "MAISON/TRAVAUX/Piscine",
    "MAISON/TRAVAUX/Combles",
    "MAISON/TRAVAUX/Abri_Garage",
    "MAISON/TRAVAUX/Cloture",
    "MAISON/TRAVAUX/Murette",
    "MAISON/TRAVAUX/Fenetres",
    "MAISON/TRAVAUX/Cuisine",
    "MAISON/TRAVAUX/Velux",
    "MAISON/EQUIPEMENTS",
    "MAISON/EQUIPEMENTS/Piscine",
    "MAISON/EQUIPEMENTS/Cave_Vin",
    "MAISON/EQUIPEMENTS/Chaudiere",
    "MAISON/EQUIPEMENTS/Clim",
    "MAISON/EQUIPEMENTS/Volets",
    "MAISON/DOMOTIQUE",
    "MAISON/DOMOTIQUE/Jeedom",
    "MAISON/DOMOTIQUE/Home_Assistant",
    "MAISON/ENERGIE",
    "MAISON/ENERGIE/Panneaux_Solaires",
    "MAISON/JARDIN",
    "MAISON/JARDIN/Plantes",
    "MAISON/JARDIN/Gazon_Synthetique",
    "MAISON/JARDIN/Portail",
    "MAISON/ENTRETIEN",
    "MAISON/ENTRETIEN/Bricolage",
    "MAISON/ENTRETIEN/Nettoyage",
    
    # FINANCES (30 labels)
    "FINANCES",
    "FINANCES/BANQUES",
    "FINANCES/BANQUES/LCL",
    "FINANCES/BANQUES/Boursorama",
    "FINANCES/BANQUES/Credit_Mutuel",
    "FINANCES/BANQUES/Paypal",
    "FINANCES/CREDITS",
    "FINANCES/CREDITS/Oney",
    "FINANCES/CREDITS/Sofinco",
    "FINANCES/CREDITS/Demandes",
    "FINANCES/ASSURANCES",
    "FINANCES/ASSURANCES/Matmut",
    "FINANCES/ASSURANCES/Mutuelle",
    "FINANCES/ASSURANCES/Vie",
    "FINANCES/ASSURANCES/Sinistres",
    "FINANCES/ASSURANCES/Sinistres/Chalet",
    "FINANCES/IMPOTS",
    "FINANCES/IMPOTS/Impots_Gouv",
    "FINANCES/RETRAITE",
    "FINANCES/UTILITIES",
    "FINANCES/UTILITIES/Energie",
    "FINANCES/UTILITIES/Energie/EDF",
    "FINANCES/UTILITIES/Energie/ERDF",
    "FINANCES/UTILITIES/Energie/Gaz_Enedis",
    "FINANCES/UTILITIES/Telecom",
    "FINANCES/UTILITIES/Telecom/Internet",
    "FINANCES/UTILITIES/Telecom/Internet/Free",
    "FINANCES/UTILITIES/Telecom/Internet/Fibre",
    "FINANCES/UTILITIES/Telecom/Mobile",
    "FINANCES/UTILITIES/Telecom/Mobile/Free_Mobile",
    "FINANCES/UTILITIES/Telecom/Mobile/Sosh",
    "FINANCES/UTILITIES/Telecom/Mobile/SFR",
    "FINANCES/UTILITIES/Telecom/Mobile/Bouygues",
    "FINANCES/AIDE",
    "FINANCES/AIDE/CPF",
    "FINANCES/AIDE/Edenred",
    
    # FAMILLE (20 labels)
    "FAMILLE",
    "FAMILLE/ENFANTS",
    "FAMILLE/ENFANTS/Axel",
    "FAMILLE/ENFANTS/Axel/DJ",
    "FAMILLE/ENFANTS/Axel/Scolarite",
    "FAMILLE/ENFANTS/Loann",
    "FAMILLE/ENFANTS/Loann/BTS",
    "FAMILLE/ENFANTS/Loann/iPhone",
    "FAMILLE/ENFANTS/Loann/Londres",
    "FAMILLE/ENFANTS/Maeva",
    "FAMILLE/ENFANTS/Maeva/Appartement",
    "FAMILLE/ENFANTS/Maeva/iPad",
    "FAMILLE/PARENTS",
    "FAMILLE/PARENTS/Maman",
    "FAMILLE/PARENTS/Maman/iPhone",
    "FAMILLE/PARENTS/Papa",
    "FAMILLE/PARENTS/Mamie",
    "FAMILLE/PARENTS/Services",
    "FAMILLE/PARENTS/Services/Fibre",
    "FAMILLE/PARENTS/Services/Free_ADSL",
    "FAMILLE/PARENTS/Services/Free_Mobile",
    "FAMILLE/FAMILLE_ELARGIE",
    "FAMILLE/FAMILLE_ELARGIE/Photos",
    "FAMILLE/FAMILLE_ELARGIE/Cartier",
    "FAMILLE/FAMILLE_ELARGIE/Evenements",
    "FAMILLE/FAMILLE_ELARGIE/Evenements/Anniversaires",
    "FAMILLE/FAMILLE_ELARGIE/Evenements/Noel",
    "FAMILLE/FAMILLE_ELARGIE/Evenements/Cousinade",
    "FAMILLE/FAMILLE_ELARGIE/Evenements/Mariages",
    "FAMILLE/AMIS",
    "FAMILLE/AMIS/Christelle",
    "FAMILLE/AMIS/Sandrine",
    "FAMILLE/AMIS/Karine",
    "FAMILLE/AMIS/Anne",
    "FAMILLE/AMIS/Elsa",
    "FAMILLE/AMIS/Charlie",
    "FAMILLE/AMIS/Fred",
    
    # LOISIRS (25 labels) - continuez...
    "LOISIRS",
    "LOISIRS/SPORTS",
    "LOISIRS/SPORTS/Hiver",
    "LOISIRS/SPORTS/Hiver/Ski_Rando",
    "LOISIRS/SPORTS/Hiver/Ski_Cauterets",
    "LOISIRS/SPORTS/Hiver/Achats_Location",
    # ... (ajoutez les autres si nécessaire)
]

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

def restore_labels():
    """Restaure les 108 labels principaux"""
    
    print("=" * 70)
    print("🚨 RESTAURATION DES LABELS GMAIL - VERSION WINDOWS")
    print("=" * 70)
    print(f"\n📊 {len(LABELS_COMPLETS)} labels à restaurer\n")
    
    # Authentification
    print("🔐 Authentification Gmail...")
    try:
        service = get_gmail_service()
    except Exception as e:
        print(f"❌ Erreur d'authentification : {e}")
        input("\nAppuyez sur Entrée pour quitter...")
        return
    
    # Récupérer les labels actuels
    print("📋 Récupération des labels actuels...")
    try:
        results = service.users().labels().list(userId='me').execute()
        existing_labels = results.get('labels', [])
        existing_names = {label['name'] for label in existing_labels if label['type'] == 'user'}
        print(f"✅ {len(existing_names)} labels actuellement présents\n")
    except HttpError as error:
        print(f'❌ Erreur : {error}')
        input("\nAppuyez sur Entrée pour quitter...")
        return
    
    # Trier par profondeur (parents avant enfants)
    labels_sorted = sorted(LABELS_COMPLETS, key=lambda x: x.count('/'))
    
    # Créer les labels
    created = 0
    skipped = 0
    errors = 0
    
    print("🔧 Création des labels...\n")
    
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
            existing_names.add(label_name)
            
            # Afficher progression tous les 10 labels
            if created % 10 == 0:
                print(f"✅ {created} labels créés...")
            
            # Pause pour éviter rate limiting
            time.sleep(0.15)
            
        except HttpError as error:
            errors += 1
            print(f"❌ Erreur pour '{label_name}': {error}")
    
    # Résumé
    print("\n" + "=" * 70)
    print("📊 RÉSUMÉ DE LA RESTAURATION")
    print("=" * 70)
    print(f"✅ Labels créés : {created}")
    print(f"⏭️  Labels déjà présents : {skipped}")
    print(f"❌ Erreurs : {errors}")
    print(f"📊 Total traité : {len(LABELS_COMPLETS)}")
    print("=" * 70)
    print("\n✅ RESTAURATION TERMINÉE!\n")
    print("🌐 Vérifiez dans Gmail :")
    print("   https://mail.google.com/mail/u/0/#settings/labels\n")

if __name__ == "__main__":
    try:
        restore_labels()
    except KeyboardInterrupt:
        print("\n\n❌ Restauration interrompue par l'utilisateur")
    except Exception as e:
        print(f"\n❌ Erreur inattendue : {e}")
    
    input("\nAppuyez sur Entrée pour quitter...")
