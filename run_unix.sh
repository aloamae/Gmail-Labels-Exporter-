#!/bin/bash

echo "================================================================================"
echo "📧 EXPORTATEUR DE LIBELLÉS GMAIL"
echo "================================================================================"
echo ""

# Vérifier si Python est installé
if ! command -v python3 &> /dev/null
then
    echo "❌ Python 3 n'est pas installé"
    echo "📥 Installez Python 3 avec votre gestionnaire de paquets"
    exit 1
fi

echo "✅ Python 3 détecté"
echo ""

# Vérifier si les dépendances sont installées
echo "🔍 Vérification des dépendances..."
if ! python3 -c "import googleapiclient" &> /dev/null
then
    echo "📦 Installation des dépendances..."
    pip3 install -r requirements.txt
    if [ $? -ne 0 ]; then
        echo "❌ Erreur lors de l'installation des dépendances"
        exit 1
    fi
    echo "✅ Dépendances installées"
else
    echo "✅ Dépendances déjà installées"
fi
echo ""

# Vérifier si credentials.json existe
if [ ! -f "credentials.json" ]; then
    echo "❌ ERREUR: Le fichier credentials.json est introuvable!"
    echo ""
    echo "📋 Veuillez suivre les instructions dans INSTRUCTIONS.md pour :"
    echo "   1. Créer un projet Google Cloud"
    echo "   2. Activer l'API Gmail"
    echo "   3. Télécharger le fichier credentials.json"
    echo ""
    exit 1
fi

echo "✅ Fichier credentials.json trouvé"
echo ""

# Lancer le script
echo "🚀 Lancement du script..."
echo ""
python3 gmail_labels_exporter.py

echo ""
echo "================================================================================"
echo "🎉 Terminé!"
echo "================================================================================"
