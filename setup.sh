#!/bin/bash
# Singapore Career Pulse - UV Setup Script
# This script automates the setup process using UV

set -e  # Exit on error

echo "=================================================="
echo "  Singapore Career Pulse - Setup Script"
echo "  Using UV for fast dependency management"
echo "=================================================="
echo ""

# Check if UV is installed
if ! command -v uv &> /dev/null; then
    echo "❌ UV is not installed."
    echo ""
    echo "Installing UV..."

    # Detect OS and install accordingly
    if [[ "$OSTYPE" == "darwin"* ]] || [[ "$OSTYPE" == "linux-gnu"* ]]; then
        # macOS or Linux
        curl -LsSf https://astral.sh/uv/install.sh | sh
    else
        # Windows or other
        echo "Please install UV manually:"
        echo "  pip install uv"
        echo "Or visit: https://docs.astral.sh/uv/"
        exit 1
    fi

    echo "✅ UV installed successfully!"
    echo ""
else
    echo "✅ UV is already installed"
    echo ""
fi

# Sync dependencies
echo "📦 Installing dependencies with UV..."
uv sync

if [ $? -eq 0 ]; then
    echo "✅ Dependencies installed successfully!"
    echo ""
else
    echo "❌ Failed to install dependencies"
    exit 1
fi

# Check if data file exists
if [ ! -f "data/SGJobData.csv" ]; then
    echo "⚠️  Warning: data/SGJobData.csv not found"
    echo "   Please make sure the data file is in the data/ directory"
    echo ""
fi

echo "=================================================="
echo "  Setup Complete! 🎉"
echo "=================================================="
echo ""
echo "Next steps:"
echo ""
echo "1. Process the data:"
echo "   uv run python process_data.py"
echo ""
echo "2. Launch the dashboard:"
echo "   uv run streamlit run streamlit_app/app.py"
echo ""
echo "3. Or explore the notebook:"
echo "   uv run jupyter notebook notebooks/01_data_processing_and_eda.ipynb"
echo ""
echo "Tip: You can also activate the virtual environment:"
echo "   source .venv/bin/activate"
echo ""
echo "=================================================="
