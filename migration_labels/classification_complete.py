# -*- coding: utf-8 -*-
"""
CLASSIFICATION INTELLIGENTE COMPLÈTE DES EMAILS
Basé sur l'analyse de vos 665 labels Gmail originaux
Version exhaustive avec 200+ règles de classification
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

# ============================================================================
# RÈGLES DE CLASSIFICATION EXHAUSTIVES
# Format: (motif, label_à_appliquer, type_recherche)
# type_recherche: 'from' (expéditeur), 'subject' (sujet), 'any' (partout)
# ============================================================================

CLASSIFICATION_RULES = [
    
    # ========================================================================
    # 1. 🤖 AI_OUTID - Intelligence Artificielle & Tech
    # ========================================================================
    
    # ENTREPRISE / Freelance
    ('freelance', 'AI_OUTID/ENTREPRISE/Freelance', 'subject'),
    ('auto-entrepreneur', 'AI_OUTID/ENTREPRISE/Freelance', 'any'),
    ('facture', 'AI_OUTID/ENTREPRISE/Freelance', 'subject'),
    
    # FORMATION
    ('bootcamp', 'AI_OUTID/FORMATION/Bootcamps', 'any'),
    ('masterclass', 'AI_OUTID/FORMATION/Masterclass', 'any'),
    ('mentorat', 'AI_OUTID/FORMATION/Mentorat', 'any'),
    ('moncompteformation', 'AI_OUTID/FORMATION/CPF', 'from'),
    
    # KDP
    ('kindle', 'AI_OUTID/KDP', 'any'),
    ('kdp', 'AI_OUTID/KDP', 'any'),
    
    # N8N
    ('n8n.io', 'AI_OUTID/N8N', 'from'),
    ('n8n', 'AI_OUTID/N8N', 'any'),
    
    # OUTILS
    ('midjourney', 'AI_OUTID/OUTILS/Images', 'from'),
    ('dall-e', 'AI_OUTID/OUTILS/Images', 'any'),
    ('stable diffusion', 'AI_OUTID/OUTILS/Images', 'any'),
    ('suno', 'AI_OUTID/OUTILS/Musique', 'any'),
    ('gamma.app', 'AI_OUTID/OUTILS/Presentations', 'from'),
    ('runway', 'AI_OUTID/OUTILS/Videos', 'any'),
    
    # PROJETS
    ('figma.com', 'AI_OUTID/PROJETS/Figma', 'from'),
    ('figma', 'AI_OUTID/PROJETS/Figma', 'subject'),
    ('obsidian', 'AI_OUTID/PROJETS/Obsidian', 'any'),
    ('langgraph', 'AI_OUTID/PROJETS/Langgraph_RAG', 'any'),
    ('llama', 'AI_OUTID/PROJETS/Llama', 'subject'),
    ('telegram bot', 'AI_OUTID/PROJETS/Telegram', 'any'),
    ('taaft', 'AI_OUTID/PROJETS/TAAFT', 'any'),
    
    # SERVEURS
    ('hostinger', 'AI_OUTID/SERVEURS/Hostinger', 'from'),
    ('1min.ai', 'AI_OUTID/SERVEURS/1minAI', 'from'),
    
    # ========================================================================
    # 2. 💼 PRO - Professionnel
    # ========================================================================
    
    # ENTREPRISES
    ('capgemini', 'PRO/ENTREPRISES/Capgemini', 'from'),
    ('cheops', 'PRO/ENTREPRISES/Cheops', 'from'),
    ('b2si', 'PRO/ENTREPRISES/B2SI', 'from'),
    ('sogeti', 'PRO/ENTREPRISES/Sogeti', 'from'),
    ('kutralam', 'PRO/ENTREPRISES/Kutralam', 'from'),
    
    # FUTURING_LAB (nombreuses variantes!)
    ('futuring', 'PRO/FUTURING_LAB', 'any'),
    ('futuringlab', 'PRO/FUTURING_LAB', 'any'),
    ('mariolab', 'PRO/FUTURING_LAB/Projets', 'any'),
    ('marty', 'PRO/FUTURING_LAB/Projets', 'any'),
    ('module vote', 'PRO/FUTURING_LAB/Projets', 'subject'),
    ('thinktank', 'PRO/FUTURING_LAB/ThinkTank', 'any'),
    ('prototypage', 'PRO/FUTURING_LAB/Prototypage', 'subject'),
    ('portail', 'PRO/FUTURING_LAB/Portail', 'subject'),
    
    # FORMATIONS
    ('afib', 'PRO/FORMATIONS/AFIB', 'from'),
    ('avolys', 'PRO/FORMATIONS/Avolys', 'from'),
    ('mcse', 'PRO/FORMATIONS/Certifications/MCSE', 'subject'),
    ('microsoft certification', 'PRO/FORMATIONS/Certifications/MCSE', 'any'),
    
    # FREELANCE
    ('urssaf', 'PRO/FREELANCE/Autoentrepreneur', 'from'),
    ('auto-entrepreneur', 'PRO/FREELANCE/Autoentrepreneur', 'subject'),
    
    # RECHERCHE EMPLOI
    ('pole-emploi', 'PRO/RECHERCHE_EMPLOI/Pole_Emploi', 'from'),
    ('pôle emploi', 'PRO/RECHERCHE_EMPLOI/Pole_Emploi', 'from'),
    ('candidature', 'PRO/RECHERCHE_EMPLOI/CV', 'subject'),
    ('cv', 'PRO/RECHERCHE_EMPLOI/CV', 'subject'),
    ('licenciement', 'PRO/RECHERCHE_EMPLOI/Dossiers', 'subject'),
    ('assedic', 'PRO/RECHERCHE_EMPLOI/Pole_Emploi', 'from'),
    
    # ========================================================================
    # 3. 🎵 MUSIQUE
    # ========================================================================
    
    # GROUPES
    ('fivefallsmusic', 'MUSIQUE/GROUPES/FiveFallsMusic', 'any'),
    ('musiscene', 'MUSIQUE/GROUPES/MusisScene_2016', 'any'),
    
    # INSTRUMENTS
    ('basse', 'MUSIQUE/INSTRUMENTS/Basse', 'subject'),
    ('bass guitar', 'MUSIQUE/INSTRUMENTS/Basse', 'any'),
    ('thomann', 'MUSIQUE/INSTRUMENTS/Basse/Matos', 'from'),
    ('woodbrass', 'MUSIQUE/INSTRUMENTS/Basse/Matos', 'from'),
    ('piano', 'MUSIQUE/INSTRUMENTS/Piano', 'subject'),
    ('guitare', 'MUSIQUE/INSTRUMENTS/Guitare', 'subject'),
    ('guitar', 'MUSIQUE/INSTRUMENTS/Guitare', 'any'),
    ('harmonica', 'MUSIQUE/INSTRUMENTS/Harmonica', 'subject'),
    ('clavier midi', 'MUSIQUE/INSTRUMENTS/Clavier_MIDI', 'any'),
    ('ampli', 'MUSIQUE/INSTRUMENTS/Amplis', 'subject'),
    ('amplificateur', 'MUSIQUE/INSTRUMENTS/Amplis', 'subject'),
    
    # STUDIO
    ('home studio', 'MUSIQUE/STUDIO/Home_Studio', 'any'),
    ('enregistrement', 'MUSIQUE/STUDIO/Chansons', 'subject'),
    ('mixage', 'MUSIQUE/STUDIO/Chansons', 'subject'),
    
    # FORMATION
    ('ecole de musique', 'MUSIQUE/FORMATION/Ecole_Musique', 'any'),
    ('cours de musique', 'MUSIQUE/FORMATION/Ecole_Musique', 'subject'),
    ('solfège', 'MUSIQUE/FORMATION/Solfege', 'subject'),
    
    # ARTISTES
    ('marcus miller', 'MUSIQUE/ARTISTES/Marcus_Miller', 'any'),
    ('reggae', 'MUSIQUE/ARTISTES/Reggae_Sunska', 'any'),
    
    # ========================================================================
    # 4. 🏍️ VEHICULES
    # ========================================================================
    
    # MOTOS - ENDURO
    ('enduro', 'VEHICULES/MOTOS/Enduro', 'subject'),
    ('gpx', 'VEHICULES/MOTOS/Enduro/GPX', 'any'),
    ('husqvarna', 'VEHICULES/MOTOS/Enduro', 'any'),
    ('stage moto', 'VEHICULES/MOTOS/Enduro/Stages', 'subject'),
    ('goudurix', 'VEHICULES/MOTOS/Enduro/Stages', 'any'),
    
    # MOTOS - ROUTE - YAMAHA
    ('yamaha', 'VEHICULES/MOTOS/Route/Yamaha', 'any'),
    ('mt-09', 'VEHICULES/MOTOS/Route/Yamaha/MT09', 'any'),
    ('mt09', 'VEHICULES/MOTOS/Route/Yamaha/MT09', 'any'),
    ('xsr900', 'VEHICULES/MOTOS/Route/Yamaha/XSR900', 'any'),
    ('xsr 900', 'VEHICULES/MOTOS/Route/Yamaha/XSR900', 'any'),
    ('tracer 900', 'VEHICULES/MOTOS/Route/Yamaha/Tracer900', 'any'),
    ('tracer900', 'VEHICULES/MOTOS/Route/Yamaha/Tracer900', 'any'),
    
    # MOTOS - Général
    ('moto', 'VEHICULES/MOTOS', 'subject'),
    ('motorcycle', 'VEHICULES/MOTOS', 'any'),
    ('motoblouz', 'VEHICULES/MOTOS/Accessoires', 'from'),
    ('dafy', 'VEHICULES/MOTOS/Accessoires', 'from'),
    ('ffm', 'VEHICULES/MOTOS/FFM', 'from'),
    ('fédération française motocycliste', 'VEHICULES/MOTOS/FFM', 'any'),
    ('circuit', 'VEHICULES/MOTOS/Circuits', 'subject'),
    ('assurance moto', 'VEHICULES/MOTOS/Assurance', 'subject'),
    ('remorque moto', 'VEHICULES/UTILITAIRES/Remorques/Moto', 'any'),
    
    # AUTO
    ('dacia', 'VEHICULES/AUTO/Dacia_Duster', 'any'),
    ('duster', 'VEHICULES/AUTO/Dacia_Duster', 'any'),
    ('peugeot 307', 'VEHICULES/AUTO/Peugeot_307', 'any'),
    ('307', 'VEHICULES/AUTO/Peugeot_307', 'subject'),
    ('fiat punto', 'VEHICULES/AUTO/Fiat_Punto', 'any'),
    ('punto', 'VEHICULES/AUTO/Fiat_Punto', 'subject'),
    ('safrane', 'VEHICULES/AUTO/Safrane', 'any'),
    
    # UTILITAIRES
    ('camion', 'VEHICULES/UTILITAIRES/Camion', 'subject'),
    ('camping car', 'VEHICULES/UTILITAIRES/Camion/Amenagement', 'any'),
    ('fourgon', 'VEHICULES/UTILITAIRES/Camion/Amenagement', 'any'),
    ('remorque erde', 'VEHICULES/UTILITAIRES/Remorques/Erde', 'any'),
    
    # ENFANTS - Moto
    ('axel moto', 'VEHICULES/ENFANTS/Axel_Moto', 'any'),
    
    # ========================================================================
    # 5. 🏠 MAISON
    # ========================================================================
    
    # TRAVAUX
    ('travaux', 'MAISON/TRAVAUX', 'subject'),
    ('piscine', 'MAISON/TRAVAUX/Piscine', 'subject'),
    ('combles', 'MAISON/TRAVAUX/Combles', 'subject'),
    ('abri garage', 'MAISON/TRAVAUX/Abri_Garage', 'any'),
    ('clôture', 'MAISON/TRAVAUX/Cloture', 'subject'),
    ('cloture', 'MAISON/TRAVAUX/Cloture', 'subject'),
    ('murette', 'MAISON/TRAVAUX/Murette', 'subject'),
    ('fenêtre', 'MAISON/TRAVAUX/Fenetres', 'subject'),
    ('fenetre', 'MAISON/TRAVAUX/Fenetres', 'subject'),
    ('cuisine', 'MAISON/TRAVAUX/Cuisine', 'subject'),
    ('velux', 'MAISON/TRAVAUX/Velux', 'any'),
    ('salle de bain', 'MAISON/TRAVAUX', 'subject'),
    ('douche', 'MAISON/TRAVAUX', 'subject'),
    
    # EQUIPEMENTS
    ('cave à vin', 'MAISON/EQUIPEMENTS/Cave_Vin', 'any'),
    ('chaudière', 'MAISON/EQUIPEMENTS/Chaudiere', 'any'),
    ('chaudiere', 'MAISON/EQUIPEMENTS/Chaudiere', 'any'),
    ('climatisation', 'MAISON/EQUIPEMENTS/Clim', 'any'),
    ('clim', 'MAISON/EQUIPEMENTS/Clim', 'subject'),
    ('volet', 'MAISON/EQUIPEMENTS/Volets', 'subject'),
    ('volets roulants', 'MAISON/EQUIPEMENTS/Volets', 'any'),
    
    # DOMOTIQUE
    ('jeedom', 'MAISON/DOMOTIQUE/Jeedom', 'any'),
    ('home assistant', 'MAISON/DOMOTIQUE/Home_Assistant', 'any'),
    ('domotique', 'MAISON/DOMOTIQUE', 'subject'),
    
    # ENERGIE
    ('panneau solaire', 'MAISON/ENERGIE/Panneaux_Solaires', 'any'),
    ('photovoltaïque', 'MAISON/ENERGIE/Panneaux_Solaires', 'any'),
    ('photovoltaique', 'MAISON/ENERGIE/Panneaux_Solaires', 'any'),
    ('solaire', 'MAISON/ENERGIE/Panneaux_Solaires', 'subject'),
    
    # JARDIN
    ('plantes', 'MAISON/JARDIN/Plantes', 'subject'),
    ('jardin', 'MAISON/JARDIN/Plantes', 'subject'),
    ('gazon synthétique', 'MAISON/JARDIN/Gazon_Synthetique', 'any'),
    ('gazon synthetique', 'MAISON/JARDIN/Gazon_Synthetique', 'any'),
    ('portail', 'MAISON/JARDIN/Portail', 'subject'),
    
    # ENTRETIEN
    ('bricolage', 'MAISON/ENTRETIEN/Bricolage', 'subject'),
    ('leroy merlin', 'MAISON/ENTRETIEN/Bricolage', 'from'),
    ('brico dépôt', 'MAISON/ENTRETIEN/Bricolage', 'from'),
    ('castorama', 'MAISON/ENTRETIEN/Bricolage', 'from'),
    ('nettoyage', 'MAISON/ENTRETIEN/Nettoyage', 'subject'),
    
    # ========================================================================
    # 6. 💰 FINANCES
    # ========================================================================
    
    # BANQUES
    ('lcl.fr', 'FINANCES/BANQUES/LCL', 'from'),
    ('lcl.com', 'FINANCES/BANQUES/LCL', 'from'),
    ('boursorama', 'FINANCES/BANQUES/Boursorama', 'from'),
    ('creditmutuel', 'FINANCES/BANQUES/Credit_Mutuel', 'from'),
    ('crédit mutuel', 'FINANCES/BANQUES/Credit_Mutuel', 'from'),
    ('paypal', 'FINANCES/BANQUES/Paypal', 'from'),
    
    # CREDITS
    ('oney', 'FINANCES/CREDITS/Oney', 'from'),
    ('sofinco', 'FINANCES/CREDITS/Sofinco', 'from'),
    ('demande de crédit', 'FINANCES/CREDITS/Demandes', 'subject'),
    ('crédit', 'FINANCES/CREDITS', 'subject'),
    
    # ASSURANCES
    ('matmut', 'FINANCES/ASSURANCES/Matmut', 'from'),
    ('mutuelle', 'FINANCES/ASSURANCES/Mutuelle', 'subject'),
    ('assurance vie', 'FINANCES/ASSURANCES/Vie', 'subject'),
    ('sinistre', 'FINANCES/ASSURANCES/Sinistres', 'subject'),
    ('assurance', 'FINANCES/ASSURANCES', 'subject'),
    
    # IMPOTS
    ('impots.gouv', 'FINANCES/IMPOTS/Impots_Gouv', 'from'),
    ('impôts.gouv', 'FINANCES/IMPOTS/Impots_Gouv', 'from'),
    ('déclaration fiscale', 'FINANCES/IMPOTS/Impots_Gouv', 'subject'),
    ('taxe', 'FINANCES/IMPOTS', 'subject'),
    
    # RETRAITE
    ('retraite', 'FINANCES/RETRAITE', 'subject'),
    ('agirc', 'FINANCES/RETRAITE', 'from'),
    ('arrco', 'FINANCES/RETRAITE', 'from'),
    
    # UTILITIES - ENERGIE
    ('edf.fr', 'FINANCES/UTILITIES/Energie/EDF', 'from'),
    ('edf.com', 'FINANCES/UTILITIES/Energie/EDF', 'from'),
    ('enedis', 'FINANCES/UTILITIES/Energie/ERDF', 'from'),
    ('erdf', 'FINANCES/UTILITIES/Energie/ERDF', 'from'),
    ('facture électricité', 'FINANCES/UTILITIES/Energie/EDF', 'subject'),
    ('facture gaz', 'FINANCES/UTILITIES/Energie/Gaz_Enedis', 'subject'),
    
    # UTILITIES - TELECOM
    ('free.fr', 'FINANCES/UTILITIES/Telecom/Internet/Free', 'from'),
    ('fibre', 'FINANCES/UTILITIES/Telecom/Internet/Fibre', 'subject'),
    ('adsl', 'FINANCES/UTILITIES/Telecom/Internet', 'subject'),
    ('freemobile', 'FINANCES/UTILITIES/Telecom/Mobile/Free_Mobile', 'from'),
    ('sosh.fr', 'FINANCES/UTILITIES/Telecom/Mobile/Sosh', 'from'),
    ('sfr.fr', 'FINANCES/UTILITIES/Telecom/Mobile/SFR', 'from'),
    ('bouyguestelecom', 'FINANCES/UTILITIES/Telecom/Mobile/Bouygues', 'from'),
    
    # AIDE
    ('cpf', 'FINANCES/AIDE/CPF', 'subject'),
    ('compte personnel de formation', 'FINANCES/AIDE/CPF', 'any'),
    ('edenred', 'FINANCES/AIDE/Edenred', 'from'),
    
    # ========================================================================
    # 7. 👨👩👧👦 FAMILLE
    # ========================================================================
    
    # ENFANTS - Axel
    ('axel', 'FAMILLE/ENFANTS/Axel', 'any'),
    ('axel dj', 'FAMILLE/ENFANTS/Axel/DJ', 'any'),
    ('scolarité axel', 'FAMILLE/ENFANTS/Axel/Scolarite', 'any'),
    
    # ENFANTS - Loann
    ('loann', 'FAMILLE/ENFANTS/Loann', 'any'),
    ('bts', 'FAMILLE/ENFANTS/Loann/BTS', 'subject'),
    ('londres', 'FAMILLE/ENFANTS/Loann/Londres', 'any'),
    
    # ENFANTS - Maeva
    ('maeva', 'FAMILLE/ENFANTS/Maeva', 'any'),
    ('appartement maeva', 'FAMILLE/ENFANTS/Maeva/Appartement', 'any'),
    
    # PARENTS
    ('maman', 'FAMILLE/PARENTS/Maman', 'any'),
    ('papa', 'FAMILLE/PARENTS/Papa', 'any'),
    ('mamie', 'FAMILLE/PARENTS/Mamie', 'any'),
    
    # FAMILLE ELARGIE
    ('photos famille', 'FAMILLE/FAMILLE_ELARGIE/Photos', 'subject'),
    ('cartier', 'FAMILLE/FAMILLE_ELARGIE/Cartier', 'any'),
    ('anniversaire', 'FAMILLE/FAMILLE_ELARGIE/Evenements/Anniversaires', 'subject'),
    ('noël', 'FAMILLE/FAMILLE_ELARGIE/Evenements/Noel', 'subject'),
    ('noel', 'FAMILLE/FAMILLE_ELARGIE/Evenements/Noel', 'subject'),
    ('cousinade', 'FAMILLE/FAMILLE_ELARGIE/Evenements/Cousinade', 'subject'),
    ('mariage', 'FAMILLE/FAMILLE_ELARGIE/Evenements/Mariages', 'subject'),
    
    # AMIS
    ('christelle', 'FAMILLE/AMIS/Christelle', 'any'),
    ('sandrine', 'FAMILLE/AMIS/Sandrine', 'any'),
    ('karine', 'FAMILLE/AMIS/Karine', 'any'),
    ('anne', 'FAMILLE/AMIS/Anne', 'from'),
    ('elsa', 'FAMILLE/AMIS/Elsa', 'any'),
    ('charlie', 'FAMILLE/AMIS/Charlie', 'any'),
    ('fred', 'FAMILLE/AMIS/Fred', 'from'),
    
    # ========================================================================
    # 8. 🏔️ LOISIRS
    # ========================================================================
    
    # SPORTS - HIVER
    ('ski', 'LOISIRS/SPORTS/Hiver', 'subject'),
    ('ski rando', 'LOISIRS/SPORTS/Hiver/Ski_Rando', 'any'),
    ('cauterets', 'LOISIRS/SPORTS/Hiver/Ski_Cauterets', 'any'),
    ('saint-lary', 'LOISIRS/SPORTS/Hiver', 'any'),
    ('location ski', 'LOISIRS/SPORTS/Hiver/Achats_Location', 'subject'),
    
    # SPORTS - VTT
    ('vtt', 'LOISIRS/SPORTS/VTT', 'subject'),
    ('vtt enduro', 'LOISIRS/SPORTS/VTT/Enduro', 'any'),
    ('vélo', 'LOISIRS/SPORTS/Cyclisme/Velo', 'subject'),
    ('velo', 'LOISIRS/SPORTS/Cyclisme/Velo', 'subject'),
    ('vcub', 'LOISIRS/SPORTS/Cyclisme', 'any'),
    
    # SPORTS - EAU
    ('surf', 'LOISIRS/SPORTS/Eau/Surf', 'subject'),
    
    # SPORTS - Le Barp
    ('tennis le barp', 'LOISIRS/SPORTS/Le_Barp/Tennis', 'any'),
    ('handball', 'LOISIRS/SPORTS/Le_Barp/Hand', 'subject'),
    ('hand', 'LOISIRS/SPORTS/Le_Barp/Hand', 'subject'),
    ('football', 'LOISIRS/SPORTS/Le_Barp/Foot', 'subject'),
    ('foot', 'LOISIRS/SPORTS/Le_Barp/Foot', 'subject'),
    
    # SPORTS - COMBAT
    ('boxe', 'LOISIRS/SPORTS/Combat/Boxe', 'subject'),
    
    # SPORTS - FITNESS
    ('fitness', 'LOISIRS/SPORTS/Fitness/Musculation', 'subject'),
    ('musculation', 'LOISIRS/SPORTS/Fitness/Musculation', 'subject'),
    ('salle de sport', 'LOISIRS/SPORTS/Fitness', 'any'),
    
    # SPORTS - AUTRES
    ('marathon', 'LOISIRS/SPORTS/Autres/Marathon', 'subject'),
    
    # MONTAGNE
    ('randonnée', 'LOISIRS/MONTAGNE/Randonnees', 'subject'),
    ('randonnee', 'LOISIRS/MONTAGNE/Randonnees', 'subject'),
    ('montagne', 'LOISIRS/MONTAGNE', 'subject'),
    ('pyrénées', 'LOISIRS/MONTAGNE/Spots/Pyrenees', 'any'),
    ('pyrenees', 'LOISIRS/MONTAGNE/Spots/Pyrenees', 'any'),
    
    # ACTIVITES
    ('billard', 'LOISIRS/ACTIVITES/Billard', 'subject'),
    ('refuge bordeaux', 'LOISIRS/ACTIVITES/Refuge_Bordeaux', 'any'),
    ('lpo', 'LOISIRS/ACTIVITES/LPO_Animaux', 'from'),
    
    # ========================================================================
    # 9. ✈️ VOYAGES
    # ========================================================================
    
    # DESTINATIONS - France
    ('corse', 'VOYAGES/DESTINATIONS/France/Corse', 'any'),
    ('ardèche', 'VOYAGES/DESTINATIONS/France/Ardeche', 'any'),
    ('ardeche', 'VOYAGES/DESTINATIONS/France/Ardeche', 'any'),
    ('nice', 'VOYAGES/DESTINATIONS/France/Nice', 'any'),
    
    # DESTINATIONS - Europe
    ('barcelone', 'VOYAGES/DESTINATIONS/Europe/Espagne/Barcelone', 'any'),
    ('palamos', 'VOYAGES/DESTINATIONS/Europe/Espagne/Palamos', 'any'),
    ('lisbonne', 'VOYAGES/DESTINATIONS/Europe/Portugal/Lisbonne', 'any'),
    ('sardaigne', 'VOYAGES/DESTINATIONS/Europe/Italie/Sardaigne', 'any'),
    ('londres', 'VOYAGES/DESTINATIONS/Europe/UK/Londres', 'any'),
    
    # HEBERGEMENTS
    ('mobil home', 'VOYAGES/HEBERGEMENTS/Mobil_Home_Biscarosse', 'any'),
    ('biscarrosse', 'VOYAGES/HEBERGEMENTS/Mobil_Home_Biscarosse', 'any'),
    ('booking', 'VOYAGES/HEBERGEMENTS', 'from'),
    ('airbnb', 'VOYAGES/HEBERGEMENTS', 'from'),
    
    # RESERVATIONS
    ('réservation', 'VOYAGES/RESERVATIONS', 'subject'),
    ('reservation', 'VOYAGES/RESERVATIONS', 'subject'),
    ('caldea', 'VOYAGES/RESERVATIONS/Caldea', 'any'),
    
    # TRANSPORT
    ('sncf', 'VOYAGES/TRANSPORT/SNCF', 'from'),
    ('tgv', 'VOYAGES/TRANSPORT/SNCF', 'subject'),
    ('easyjet', 'VOYAGES/TRANSPORT/Vols/Easyjet', 'from'),
    ('viamichelin', 'VOYAGES/TRANSPORT', 'from'),
    
    # ========================================================================
    # 10. 💻 INFORMATIQUE
    # ========================================================================
    
    # SYSTEMES - Windows
    ('windows', 'INFORMATIQUE/SYSTEMES/Windows', 'subject'),
    ('microsoft windows', 'INFORMATIQUE/SYSTEMES/Windows', 'any'),
    ('windows 10', 'INFORMATIQUE/SYSTEMES/Windows', 'subject'),
    ('windows 11', 'INFORMATIQUE/SYSTEMES/Windows', 'subject'),
    
    # SYSTEMES - Linux
    ('linux', 'INFORMATIQUE/SYSTEMES/Linux', 'subject'),
    ('ubuntu', 'INFORMATIQUE/SYSTEMES/Linux', 'any'),
    ('debian', 'INFORMATIQUE/SYSTEMES/Linux', 'any'),
    ('raspberry', 'INFORMATIQUE/SYSTEMES/Linux/Reseau', 'any'),
    
    # SYSTEMES - Virtualisation
    ('vmware', 'INFORMATIQUE/SYSTEMES/Virtualisation/VMware', 'any'),
    ('vcenter', 'INFORMATIQUE/SYSTEMES/Virtualisation/vCenter', 'any'),
    ('esxi', 'INFORMATIQUE/SYSTEMES/Virtualisation', 'any'),
    
    # DEVELOPPEMENT - Langages
    ('python', 'INFORMATIQUE/DEVELOPPEMENT/Langages/Python', 'subject'),
    ('php', 'INFORMATIQUE/DEVELOPPEMENT/Langages/PHP_SQL', 'subject'),
    ('sql', 'INFORMATIQUE/DEVELOPPEMENT/Langages/PHP_SQL', 'subject'),
    
    # DEVELOPPEMENT - Outils
    ('gitlab', 'INFORMATIQUE/DEVELOPPEMENT/Outils/GitLab', 'from'),
    ('github', 'INFORMATIQUE/DEVELOPPEMENT/Outils/GitLab', 'from'),
    ('power bi', 'INFORMATIQUE/DEVELOPPEMENT/Outils/Power_BI', 'any'),
    
    # SERVEURS - Cloud
    ('ovh', 'INFORMATIQUE/SERVEURS/Cloud/OVH', 'from'),
    
    # SERVEURS - Reseau
    ('dns', 'INFORMATIQUE/SERVEURS/Reseau/DNS', 'subject'),
    ('vpn', 'INFORMATIQUE/SERVEURS/Reseau/VPN', 'subject'),
    ('dyndns', 'INFORMATIQUE/SERVEURS/Reseau/Dyndns', 'any'),
    ('gandi', 'INFORMATIQUE/SERVEURS/Reseau/DNS', 'from'),
    
    # MATERIEL - Micro
    ('raspberry pi', 'INFORMATIQUE/MATERIEL/Micro/Raspberry', 'any'),
    
    # MATERIEL - Peripheriques
    ('imprimante', 'INFORMATIQUE/MATERIEL/Peripheriques/Imprimantes', 'subject'),
    ('hp printer', 'INFORMATIQUE/MATERIEL/Peripheriques/Imprimantes', 'any'),
    ('ups', 'INFORMATIQUE/MATERIEL/Peripheriques/UPS', 'subject'),
    ('onduleur', 'INFORMATIQUE/MATERIEL/Peripheriques/UPS', 'subject'),
    
    # MATERIEL - Reseau
    ('wifi', 'INFORMATIQUE/MATERIEL/Reseau/WiFi', 'subject'),
    ('routeur', 'INFORMATIQUE/MATERIEL/Reseau/WiFi', 'subject'),
    
    # MATERIEL - Stockage
    ('nas', 'INFORMATIQUE/MATERIEL/Stockage/NAS_Synology', 'subject'),
    ('synology', 'INFORMATIQUE/MATERIEL/Stockage/NAS_Synology', 'from'),
    
    # MOBILES - Android
    ('android', 'INFORMATIQUE/MOBILES/Android', 'subject'),
    
    # MOBILES - iOS
    ('iphone', 'INFORMATIQUE/MOBILES/iOS/iPhone', 'subject'),
    ('apple', 'INFORMATIQUE/MOBILES/iOS', 'from'),
    
    # MOBILES - Marques
    ('htc', 'INFORMATIQUE/MOBILES/Marques/HTC', 'any'),
    ('samsung', 'INFORMATIQUE/MOBILES/Marques/Samsung', 'any'),
    
    # LOGICIELS - Microsoft
    ('licence microsoft', 'INFORMATIQUE/LOGICIELS/Microsoft/Licences', 'subject'),
    ('office 365', 'INFORMATIQUE/LOGICIELS/Microsoft/Licences', 'any'),
    
    # LOGICIELS - Antivirus
    ('antivirus', 'INFORMATIQUE/LOGICIELS/Antivirus', 'subject'),
    ('avg', 'INFORMATIQUE/LOGICIELS/Antivirus', 'from'),
    ('norton', 'INFORMATIQUE/LOGICIELS/Antivirus', 'from'),
    
    # LOGICIELS - Backup
    ('backup', 'INFORMATIQUE/LOGICIELS/Backup', 'subject'),
    ('sauvegarde', 'INFORMATIQUE/LOGICIELS/Backup', 'subject'),
    
    # SUPPORT
    ('teamviewer', 'INFORMATIQUE/SUPPORT/Teamviewer', 'from'),
    ('wake on lan', 'INFORMATIQUE/SUPPORT/Wake_On_LAN', 'subject'),
    
    # ========================================================================
    # 11. 🛒 ACHATS
    # ========================================================================
    
    # MARKETPLACES
    ('amazon', 'ACHATS/MARKETPLACES/Amazon', 'from'),
    ('ebay', 'ACHATS/MARKETPLACES/Ebay', 'from'),
    ('cdiscount', 'ACHATS/MARKETPLACES/Cdiscount', 'from'),
    ('rue du commerce', 'ACHATS/MARKETPLACES/Rue_Commerce', 'from'),
    
    # SECONDE MAIN
    ('leboncoin', 'ACHATS/SECONDE_MAIN/Leboncoin', 'from'),
    ('le bon coin', 'ACHATS/SECONDE_MAIN/Leboncoin', 'from'),
    ('vinted', 'ACHATS/SECONDE_MAIN/Vinted', 'from'),
    ('ledeuxmains', 'ACHATS/SECONDE_MAIN/Ledeuxmains', 'from'),
    
    # SERVICES
    ('chronodrive', 'ACHATS/SERVICES/Chronodrive', 'from'),
    ('livertout', 'ACHATS/SERVICES/Livertout', 'from'),
    ('groupon', 'ACHATS/SERVICES/Groupon', 'from'),
    ('decathlon', 'ACHATS/SERVICES/Decathlon', 'from'),
    
    # GESTION
    ('vente', 'ACHATS/GESTION/Ventes', 'subject'),
    
    # ========================================================================
    # 12. 🎮 MULTIMEDIA
    # ========================================================================
    
    # STREAMING
    ('plex', 'MULTIMEDIA/STREAMING/Plex', 'any'),
    ('netflix', 'MULTIMEDIA/STREAMING', 'from'),
    ('iptv', 'MULTIMEDIA/STREAMING/IPTV', 'subject'),
    
    # TV
    ('canal+', 'MULTIMEDIA/TV/Canal', 'from'),
    ('canal plus', 'MULTIMEDIA/TV/Canal', 'from'),
    ('tnt', 'MULTIMEDIA/TV/TNT_Sat', 'subject'),
    ('sky', 'MULTIMEDIA/TV/Sky', 'from'),
    
    # GAMING - Consoles
    ('playstation', 'MULTIMEDIA/GAMING/Consoles/PlayStation', 'from'),
    ('ps4', 'MULTIMEDIA/GAMING/Consoles/PlayStation', 'any'),
    ('ps5', 'MULTIMEDIA/GAMING/Consoles/PlayStation', 'any'),
    ('xbox', 'MULTIMEDIA/GAMING/Consoles/Xbox_Live', 'from'),
    ('nintendo', 'MULTIMEDIA/GAMING/Consoles/Nintendo', 'from'),
    ('switch', 'MULTIMEDIA/GAMING/Consoles/Nintendo', 'subject'),
    
    # GAMING - Jeux
    ('jeu vidéo', 'MULTIMEDIA/GAMING/Jeux', 'subject'),
    ('jeu video', 'MULTIMEDIA/GAMING/Jeux', 'subject'),
    ('fdjeux', 'MULTIMEDIA/GAMING/Jeux/FDJeux', 'from'),
    
    # MEDIAS
    ('torrent', 'MULTIMEDIA/MEDIAS/P2P/Torrents', 'subject'),
    ('emule', 'MULTIMEDIA/MEDIAS/P2P/Emule', 'subject'),
    ('radio', 'MULTIMEDIA/MEDIAS/Radio', 'subject'),
    
    # ========================================================================
    # 13. 📚 ADMIN_DIVERS
    # ========================================================================
    
    # ADMINISTRATION
    ('administratif', 'ADMIN_DIVERS/ADMINISTRATION', 'subject'),
    ('certificat', 'ADMIN_DIVERS/ADMINISTRATION', 'subject'),
    
    # SANTE
    ('clinique', 'ADMIN_DIVERS/SANTE/Clinique', 'from'),
    ('médecin', 'ADMIN_DIVERS/SANTE/Medical', 'subject'),
    ('medecin', 'ADMIN_DIVERS/SANTE/Medical', 'subject'),
    ('rendez-vous médical', 'ADMIN_DIVERS/SANTE/Medical', 'any'),
    
    # EDUCATION
    ('cours anglais', 'ADMIN_DIVERS/EDUCATION/Anglais', 'subject'),
    ('séjour linguistique', 'ADMIN_DIVERS/EDUCATION/Anglais/Sejours_Enfants', 'any'),
    ('collège', 'ADMIN_DIVERS/EDUCATION/College_Marcheprime', 'any'),
    ('college', 'ADMIN_DIVERS/EDUCATION/College_Marcheprime', 'any'),
    
    # EMPLOI MAISON
    ('nounou', 'ADMIN_DIVERS/EMPLOI_MAISON/Nounou', 'subject'),
    ('garde enfant', 'ADMIN_DIVERS/EMPLOI_MAISON/Nounou', 'any'),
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
    
    return list(set(matched_labels))  # Dédupliquer

def classify_all_emails(limit=None):
    """Classifie tous les emails"""
    
    print("=" * 70)
    print("🚨 CLASSIFICATION INTELLIGENTE COMPLÈTE")
    print(f"   {len(CLASSIFICATION_RULES)} règles chargées")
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
        print("\n📊 TOP 30 LABELS LES PLUS UTILISÉS:")
        print("=" * 70)
        for label, count in sorted(label_stats.items(), key=lambda x: -x[1])[:30]:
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
        print(f"\n✅ Mode TEST activé (100 emails)\n")
        print(f"📊 {len(CLASSIFICATION_RULES)} règles de classification prêtes\n")
    elif choice == "2":
        limit = 1000
        print(f"\n✅ Mode MOYEN activé (1000 emails)\n")
        print(f"📊 {len(CLASSIFICATION_RULES)} règles de classification prêtes\n")
    elif choice == "3":
        limit = None
        print(f"\n✅ Mode COMPLET activé (tous les emails)\n")
        print(f"📊 {len(CLASSIFICATION_RULES)} règles de classification prêtes\n")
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
