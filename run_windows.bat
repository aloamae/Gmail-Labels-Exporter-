@echo off
chcp 65001 >nul
echo ================================================================================
echo 📧 EXPORTATEUR DE LIBELLÉS GMAIL
echo ================================================================================
echo.

REM Vérifier si Python est installé
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python n'est pas installé ou n'est pas dans le PATH
    echo 📥 Téléchargez Python sur : https://www.python.org/downloads/
    pause
    exit /b 1
)

echo ✅ Python détecté
echo.

REM Vérifier si les dépendances sont installées
echo 🔍 Vérification des dépendances...
pip show google-api-python-client >nul 2>&1
if errorlevel 1 (
    echo 📦 Installation des dépendances...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo ❌ Erreur lors de l'installation des dépendances
        pause
        exit /b 1
    )
    echo ✅ Dépendances installées
) else (
    echo ✅ Dépendances déjà installées
)
echo.

REM Vérifier si credentials.json existe
if not exist "credentials.json" (
    echo ❌ ERREUR: Le fichier credentials.json est introuvable!
    echo.
    echo 📋 Veuillez suivre les instructions dans INSTRUCTIONS.md pour :
    echo    1. Créer un projet Google Cloud
    echo    2. Activer l'API Gmail
    echo    3. Télécharger le fichier credentials.json
    echo.
    pause
    exit /b 1
)

echo ✅ Fichier credentials.json trouvé
echo.

REM Lancer le script
echo 🚀 Lancement du script...
echo.
python gmail_labels_exporter.py

echo.
echo ================================================================================
echo 🎉 Terminé!
echo ================================================================================
pause
