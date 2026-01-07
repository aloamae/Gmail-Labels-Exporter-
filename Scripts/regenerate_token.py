# -*- coding: utf-8 -*-
"""
RÉGÉNÉRATION DU TOKEN GMAIL
Supprime l'ancien token et en crée un nouveau avec les bonnes permissions
"""

import os
import pickle
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

# SCOPES COMPLETS - Gmail modify permet TOUT
SCOPES = [
    'https://www.googleapis.com/auth/gmail.modify',
    'https://www.googleapis.com/auth/gmail.labels'
]

def regenerate_token():
    """Régénère le token avec les bonnes permissions"""
    
    print("=" * 70)
    print("🔐 RÉGÉNÉRATION DU TOKEN GMAIL")
    print("=" * 70)
    print()
    
    # Vérifier que credentials.json existe
    if not os.path.exists('credentials.json'):
        print("❌ ERREUR: credentials.json introuvable!")
        print("\n📥 Téléchargez-le depuis Google Cloud Console:")
        print("   https://console.cloud.google.com/apis/credentials")
        return False
    
    print("✅ credentials.json trouvé\n")
    
    # Supprimer l'ancien token
    if os.path.exists('token.pickle'):
        print("🗑️  Suppression de l'ancien token...")
        os.remove('token.pickle')
        print("✅ Ancien token supprimé\n")
    
    # Créer un nouveau token
    print("🔑 Création d'un nouveau token...")
    print("\n⚠️  Un navigateur va s'ouvrir pour vous authentifier")
    print("   Autorisez TOUTES les permissions demandées\n")
    
    input("Appuyez sur Entrée pour continuer...")
    
    try:
        flow = InstalledAppFlow.from_client_secrets_file(
            'credentials.json', 
            SCOPES
        )
        creds = flow.run_local_server(port=0)
        
        # Sauvegarder le nouveau token
        with open('token.pickle', 'wb') as token:
            pickle.dump(creds, token)
        
        print("\n✅ Nouveau token créé avec succès!")
        print("✅ Permissions accordées:")
        for scope in SCOPES:
            print(f"   - {scope}")
        
        # Tester le token
        print("\n🧪 Test du token...")
        service = build('gmail', 'v1', credentials=creds)
        
        # Lister les labels (test lecture)
        results = service.users().labels().list(userId='me').execute()
        labels = results.get('labels', [])
        print(f"✅ Lecture OK : {len(labels)} labels trouvés")
        
        # Tester modification (créer un label test puis le supprimer)
        print("✅ Test de modification...")
        test_label = {
            'name': '_TEST_PERMISSIONS',
            'labelListVisibility': 'labelShow',
            'messageListVisibility': 'show'
        }
        
        try:
            # Créer
            created = service.users().labels().create(
                userId='me', 
                body=test_label
            ).execute()
            
            label_id = created['id']
            print(f"✅ Création OK : label test créé")
            
            # Supprimer immédiatement
            service.users().labels().delete(
                userId='me',
                id=label_id
            ).execute()
            
            print(f"✅ Suppression OK : label test supprimé")
            
        except Exception as e:
            print(f"⚠️  Modification limitée : {e}")
        
        print("\n" + "=" * 70)
        print("✅ TOKEN RÉGÉNÉRÉ AVEC SUCCÈS!")
        print("=" * 70)
        print("\n🎯 Vous pouvez maintenant relancer classification_debug.py\n")
        
        return True
        
    except Exception as e:
        print(f"\n❌ ERREUR lors de la création du token : {e}")
        return False

if __name__ == "__main__":
    print()
    regenerate_token()
    input("\nAppuyez sur Entrée pour quitter...")
