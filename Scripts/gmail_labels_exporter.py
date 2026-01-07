#!/usr/bin/env python3
"""
Script pour exporter tous les libellés Gmail
Auteur: Assistant Claude
Date: 2024
"""

import os
import json
import pickle
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
import csv
from datetime import datetime

# Portée nécessaire pour lire les libellés
SCOPES = ['https://www.googleapis.com/auth/gmail.readonly']

def get_gmail_service():
    """Authentifie et retourne le service Gmail"""
    creds = None
    
    # Le fichier token.pickle stocke les tokens d'accès et de rafraîchissement
    if os.path.exists('token.pickle'):
        with open('token.pickle', 'rb') as token:
            creds = pickle.load(token)
    
    # Si pas de credentials valides, demander à l'utilisateur de se connecter
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            if not os.path.exists('credentials.json'):
                print("❌ ERREUR: Le fichier 'credentials.json' est introuvable!")
                print("📋 Suivez les instructions dans le fichier INSTRUCTIONS.md")
                return None
            
            flow = InstalledAppFlow.from_client_secrets_file(
                'credentials.json', SCOPES)
            creds = flow.run_local_server(port=0)
        
        # Sauvegarder les credentials pour la prochaine fois
        with open('token.pickle', 'wb') as token:
            pickle.dump(creds, token)
    
    return build('gmail', 'v1', credentials=creds)

def get_all_labels(service):
    """Récupère tous les libellés du compte Gmail"""
    try:
        results = service.users().labels().list(userId='me').execute()
        labels = results.get('labels', [])
        return labels
    except HttpError as error:
        print(f'❌ Une erreur est survenue: {error}')
        return []

def export_to_txt(labels, filename='gmail_labels.txt'):
    """Exporte les libellés dans un fichier texte"""
    with open(filename, 'w', encoding='utf-8') as f:
        f.write("=" * 80 + "\n")
        f.write("LISTE COMPLÈTE DES LIBELLÉS GMAIL\n")
        f.write(f"Exporté le: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}\n")
        f.write(f"Total: {len(labels)} libellés\n")
        f.write("=" * 80 + "\n\n")
        
        # Séparer les libellés système et personnalisés
        system_labels = []
        custom_labels = []
        
        for label in labels:
            if label['type'] == 'system':
                system_labels.append(label)
            else:
                custom_labels.append(label)
        
        # Écrire les libellés système
        f.write(f"📌 LIBELLÉS SYSTÈME ({len(system_labels)})\n")
        f.write("-" * 80 + "\n")
        for label in sorted(system_labels, key=lambda x: x['name']):
            f.write(f"  • {label['name']}\n")
        
        f.write("\n" + "=" * 80 + "\n\n")
        
        # Écrire les libellés personnalisés
        f.write(f"🏷️  LIBELLÉS PERSONNALISÉS ({len(custom_labels)})\n")
        f.write("-" * 80 + "\n")
        for label in sorted(custom_labels, key=lambda x: x['name']):
            f.write(f"  • {label['name']}\n")
    
    print(f"✅ Fichier texte créé: {filename}")

def export_to_csv(labels, filename='gmail_labels.csv'):
    """Exporte les libellés dans un fichier CSV"""
    with open(filename, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['ID', 'Nom', 'Type', 'Messages Total', 'Messages Non Lus'])
        
        for label in sorted(labels, key=lambda x: x['name']):
            writer.writerow([
                label['id'],
                label['name'],
                label['type'],
                label.get('messagesTotal', 0),
                label.get('messagesUnread', 0)
            ])
    
    print(f"✅ Fichier CSV créé: {filename}")

def export_to_json(labels, filename='gmail_labels.json'):
    """Exporte les libellés dans un fichier JSON"""
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(labels, f, indent=2, ensure_ascii=False)
    
    print(f"✅ Fichier JSON créé: {filename}")

def display_hierarchy(labels):
    """Affiche la hiérarchie des libellés"""
    custom_labels = [l for l in labels if l['type'] == 'user']
    
    # Organiser par hiérarchie
    hierarchy = {}
    for label in custom_labels:
        name = label['name']
        if '/' in name:
            parts = name.split('/')
            current = hierarchy
            for part in parts:
                if part not in current:
                    current[part] = {}
                current = current[part]
        else:
            hierarchy[name] = {}
    
    def print_tree(d, indent=0):
        for key in sorted(d.keys()):
            print("  " * indent + "├── " + key)
            if d[key]:
                print_tree(d[key], indent + 1)
    
    print("\n" + "=" * 80)
    print("🌳 HIÉRARCHIE DES LIBELLÉS")
    print("=" * 80 + "\n")
    print_tree(hierarchy)

def main():
    """Fonction principale"""
    print("=" * 80)
    print("📧 EXPORTATEUR DE LIBELLÉS GMAIL")
    print("=" * 80 + "\n")
    
    # Connexion au service Gmail
    print("🔐 Connexion à Gmail...")
    service = get_gmail_service()
    
    if not service:
        return
    
    print("✅ Connexion réussie!\n")
    
    # Récupération des libellés
    print("📥 Récupération des libellés...")
    labels = get_all_labels(service)
    
    if not labels:
        print("❌ Aucun libellé trouvé.")
        return
    
    print(f"✅ {len(labels)} libellés trouvés!\n")
    
    # Statistiques
    system_count = sum(1 for l in labels if l['type'] == 'system')
    custom_count = sum(1 for l in labels if l['type'] == 'user')
    
    print("📊 STATISTIQUES")
    print("-" * 80)
    print(f"  Total libellés:       {len(labels)}")
    print(f"  Libellés système:     {system_count}")
    print(f"  Libellés personnalisés: {custom_count}")
    print()
    
    # Export dans différents formats
    print("💾 Export des données...")
    export_to_txt(labels)
    export_to_csv(labels)
    export_to_json(labels)
    
    # Afficher la hiérarchie
    display_hierarchy(labels)
    
    print("\n" + "=" * 80)
    print("✅ EXPORT TERMINÉ!")
    print("=" * 80)
    print("\nFichiers créés:")
    print("  📄 gmail_labels.txt  - Liste formatée")
    print("  📊 gmail_labels.csv  - Données tabulaires")
    print("  🗂️  gmail_labels.json - Données brutes")
    print()

if __name__ == '__main__':
    main()
