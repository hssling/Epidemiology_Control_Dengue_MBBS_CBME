@echo off
REM Batch script to create PPTX file with embedded visuals from HTML presentation

echo ===========================================
echo   DENGUE PPTX CREATOR WITH EMBEDDED VISUALS
echo ===========================================
echo.

echo This tool will create a PowerPoint PPTX file with embedded visuals
echo from the dengue teaching materials.
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ ERROR: Python is not installed or not in PATH
    echo.
    echo Please install Python 3.6+ from https://python.org
    echo Then run: pip install python-pptx Pillow
    echo.
    pause
    exit /b 1
)

echo ✅ Python found. Checking for required libraries...

REM Check for python-pptx
python -c "import pptx" >nul 2>&1
if errorlevel 1 (
    echo ❌ python-pptx library not found.
    echo Installing required libraries...
    pip install python-pptx Pillow
    if errorlevel 1 (
        echo ❌ Failed to install libraries. Please run as administrator or install manually.
        pause
        exit /b 1
    )
)

echo ✅ All required libraries installed.
echo.

REM Create the PPTX file
echo 🦟 Creating dengue presentation with embedded visuals...
python convert_to_pptx.py

if errorlevel 1 (
    echo ❌ Failed to create PPTX file.
    pause
    exit /b 1
)

echo.
echo ===========================================
echo   PPTX CREATION SUCCESSFUL!
echo ===========================================
echo.
echo 📁 File created: dengue_presentation.pptx
echo 📊 Slides: 12+ slides with embedded visuals
echo 🎨 Features: Charts, diagrams, color-coded content
echo.

echo 📖 The PPTX file includes:
echo   • Professional slide layouts
echo   • Embedded statistical charts
echo   • Visual representations of data
echo   • Color-coded educational content
echo   • Complete dengue teaching module
echo.

echo 🛠️ Next steps:
echo   1. Open dengue_presentation.pptx in PowerPoint
echo   2. Review and customize slides as needed
echo   3. Add animations or additional visuals
echo   4. Use for 60-minute lecture sessions
echo.

echo Press any key to open the file location...
pause >nul

REM Open the file location
if exist "dengue_presentation.pptx" (
    explorer /select,"dengue_presentation.pptx"
) else (
    echo File not found in current directory.
    explorer .
)

echo.
echo PPTX creation process complete!
