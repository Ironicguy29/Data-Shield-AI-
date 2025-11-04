#!/bin/bash

# DataShield LLM Setup Script

echo "🛡️  DataShield LLM - Setup Script"
echo "=================================="
echo ""

# Check Python version
echo "📋 Checking Python version..."
python3 --version

if [ $? -ne 0 ]; then
    echo "❌ Python 3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi

echo ""
echo "📦 Creating virtual environment..."
python3 -m venv venv

echo ""
echo "🔧 Activating virtual environment..."
source venv/bin/activate

echo ""
echo "📚 Installing core dependencies..."
pip install --upgrade pip

# Install packages one by one to handle issues better
echo "Installing FastAPI and Uvicorn..."
pip install fastapi uvicorn[standard] pydantic pydantic-settings

echo "Installing security libraries..."
pip install cryptography python-jose[cryptography] passlib[bcrypt]

echo "Installing LLM integrations..."
pip install openai anthropic

echo "Installing utilities..."
pip install python-dotenv pyyaml python-multipart aiohttp structlog requests

echo ""
echo "🔍 Installing Presidio (optional - may take a moment)..."
pip install presidio-analyzer presidio-anonymizer || echo "⚠️  Presidio installation failed, will use regex fallback"

echo ""
echo "📝 Setting up environment variables..."
if [ ! -f .env ]; then
    cp .env.example .env
    echo "✅ Created .env file from .env.example"
    echo "⚠️  Please edit .env and add your API keys:"
    echo "   - OPENAI_API_KEY (optional)"
    echo "   - ANTHROPIC_API_KEY (optional)"
    echo "   - SECRET_KEY (recommended for production)"
    echo "   - ENCRYPTION_KEY (recommended for production)"
else
    echo "ℹ️  .env file already exists"
fi

echo ""
echo "✅ Setup complete!"
echo ""
echo "🚀 To start the application:"
echo "   1. Activate the virtual environment: source venv/bin/activate"
echo "   2. Run quick demo: python3 quickstart.py"
echo "   3. Or start the backend: python3 backend/main.py"
echo "   4. Or run examples: python3 examples/usage_examples.py"
echo ""
echo "📖 For more information, see GETTING_STARTED.md"
