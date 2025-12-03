#!/bin/bash

# Summer to Fall Transition Dashboard Launcher
# Vanderbilt University HRE

echo "==============================================="
echo "  Summer to Fall Transition Dashboard"
echo "  Vanderbilt University - HRE"
echo "==============================================="
echo ""
echo "Starting dashboard..."
echo ""

# Navigate to the directory containing this script
cd "$(dirname "$0")"

# Launch Streamlit
streamlit run dashboard.py

echo ""
echo "Dashboard closed."
