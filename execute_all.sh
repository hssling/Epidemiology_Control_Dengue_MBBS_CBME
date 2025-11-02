#!/bin/bash

# Shell script to execute all dengue teaching materials components
# This script launches all interactive and executable components

echo "==========================================="
echo "  DENGUE TEACHING MATERIALS EXECUTOR"
echo "==========================================="
echo

echo "Starting Dengue Teaching Materials..."
echo

# Check if we're in the correct directory
if [ ! -f "index.html" ]; then
    echo "ERROR: Please run this script from the dengue materials root directory"
    echo "The script should be in the same folder as index.html"
    exit 1
fi

# Function to open files with appropriate application
open_file() {
    local file="$1"
    if command -v xdg-open &> /dev/null; then
        xdg-open "$file" 2>/dev/null &
    elif command -v open &> /dev/null; then
        open "$file" 2>/dev/null &
    else
        echo "Could not find a suitable command to open $file"
        echo "Please manually open: $file"
    fi
}

echo "[1/6] Opening main index portal..."
open_file "index.html"
sleep 2

echo "[2/6] Opening interactive visualization dashboard..."
open_file "visualizations/dengue_visualization.html"
sleep 2

echo "[3/6] Opening interactive learning module..."
open_file "interactive_content/dengue_interactive_module.html"
sleep 2

echo "[4/6] Opening surveillance dashboard specification..."
open_file "dashboards/dengue_surveillance_dashboard.md"
sleep 1

echo "[5/6] Opening quiz system (Google Apps Script)..."
open_file "quiz/dengue_mcq_quiz.js"
sleep 1

echo "[6/6] Opening video script..."
open_file "video_script/dengue_learning_video_script.md"
sleep 1

echo
echo "==========================================="
echo "  ALL COMPONENTS LAUNCHED SUCCESSFULLY!"
echo "==========================================="
echo
echo "The following components are now open:"
echo "• Main Portal (index.html)"
echo "• Interactive Visualization (dengue_visualization.html)"
echo "• Interactive Learning Module (dengue_interactive_module.html)"
echo "• Surveillance Dashboard (dengue_surveillance_dashboard.md)"
echo "• MCQ Quiz System (dengue_mcq_quiz.js)"
echo "• Video Script (dengue_learning_video_script.md)"
echo
echo "To convert PPTX XML to PowerPoint:"
echo "1. Use OpenXML SDK tools"
echo "2. Or online XML to PPTX converters"
echo "3. Or import XML directly into PowerPoint"
echo
echo "Press Enter to close this window..."
read -r
