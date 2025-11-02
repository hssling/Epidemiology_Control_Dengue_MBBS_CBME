@echo off
REM Batch script to execute all dengue teaching materials components
REM This script launches all interactive and executable components

echo ===========================================
echo   DENGUE TEACHING MATERIALS EXECUTOR
echo ===========================================
echo.

echo Starting Dengue Teaching Materials...
echo.

REM Check if we're in the correct directory
if not exist "index.html" (
    echo ERROR: Please run this script from the dengue materials root directory
    echo The script should be in the same folder as index.html
    pause
    exit /b 1
)

echo [1/6] Opening main index portal...
start index.html
timeout /t 2 /nobreak > nul

echo [2/6] Opening interactive visualization dashboard...
start visualizations\dengue_visualization.html
timeout /t 2 /nobreak > nul

echo [3/6] Opening interactive learning module...
start interactive_content\dengue_interactive_module.html
timeout /t 2 /nobreak > nul

echo [4/6] Opening surveillance dashboard specification...
start dashboards\dengue_surveillance_dashboard.md
timeout /t 1 /nobreak > nul

echo [5/6] Opening quiz system (Google Apps Script)...
start quiz\dengue_mcq_quiz.js
timeout /t 1 /nobreak > nul

echo [6/6] Opening video script...
start video_script\dengue_learning_video_script.md
timeout /t 1 /nobreak > nul

echo.
echo ===========================================
echo   ALL COMPONENTS LAUNCHED SUCCESSFULLY!
echo ===========================================
echo.
echo The following components are now open:
echo • Main Portal (index.html)
echo • Interactive Visualization (dengue_visualization.html)
echo • Interactive Learning Module (dengue_interactive_module.html)
echo • Surveillance Dashboard (dengue_surveillance_dashboard.md)
echo • MCQ Quiz System (dengue_mcq_quiz.js)
echo • Video Script (dengue_learning_video_script.md)
echo.
echo To convert PPTX XML to PowerPoint:
echo 1. Use OpenXML SDK tools
echo 2. Or online XML to PPTX converters
echo 3. Or import XML directly into PowerPoint
echo.
echo Press any key to close this window...
pause > nul
