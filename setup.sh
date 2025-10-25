#!/bin/bash
# Quick setup script for Nomi

echo "🤖 Setting up Nomi - Your Personal AI Companion"
echo ""

# Check Python version
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is required but not found. Please install Python 3.8 or higher."
    exit 1
fi

PYTHON_VERSION=$(python3 --version 2>&1 | awk '{print $2}')
echo "✓ Found Python $PYTHON_VERSION"

# Create virtual environment (optional but recommended)
if [ ! -d "venv" ]; then
    echo ""
    read -p "Create a virtual environment? (recommended) [Y/n] " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Nn]$ ]]; then
        echo "Creating virtual environment..."
        python3 -m venv venv
        echo "✓ Virtual environment created"
        echo ""
        echo "To activate it, run:"
        echo "  source venv/bin/activate"
        echo ""
    fi
fi

# Install dependencies
echo "Installing dependencies..."
if [ -d "venv" ]; then
    source venv/bin/activate
fi

pip install -r requirements.txt

if [ $? -eq 0 ]; then
    echo "✓ Dependencies installed successfully"
else
    echo "❌ Failed to install dependencies"
    exit 1
fi

# Set up .env file
if [ ! -f ".env" ]; then
    echo ""
    echo "Setting up environment file..."
    cp .env.example .env
    echo "✓ Created .env file"
    echo ""
    echo "⚠️  IMPORTANT: You need to add your Anthropic API key to the .env file"
    echo ""
    echo "Get your API key from: https://console.anthropic.com/"
    echo "Then edit .env and add your key:"
    echo "  nano .env"
    echo "or"
    echo "  open -e .env"
else
    echo "✓ .env file already exists"
fi

# Create data directory
mkdir -p data
echo "✓ Created data directory"

# Make nomi.py executable
chmod +x nomi.py
echo "✓ Made nomi.py executable"

echo ""
echo "✨ Setup complete! Here's what to do next:"
echo ""
echo "1. Add your Anthropic API key to .env file:"
echo "   nano .env"
echo ""
echo "2. Run Nomi:"
echo "   python nomi.py"
echo ""
echo "3. Or for quick commands:"
echo "   python nomi.py --help"
echo ""
echo "Happy organizing! 🎉"

