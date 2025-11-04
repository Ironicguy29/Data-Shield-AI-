# 🚀 Getting Started with DataShield LLM

Welcome to DataShield LLM! This guide will help you get up and running in minutes.

## 📋 Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Optional: OpenAI API key or Anthropic API key for full LLM integration

## ⚡ Quick Start (30 seconds)

The fastest way to see DataShield LLM in action:

```bash
# 1. Install dependencies (first time only)
pip install presidio-analyzer presidio-anonymizer spacy
python -m spacy download en_core_web_lg

# 2. Run the quick demo
python quickstart.py
```

This will show you how DataShield protects sensitive data in real-time!

## 🛠️ Full Setup

### Option 1: Automated Setup (Recommended)

```bash
# Run the setup script
./setup.sh

# This will:
# - Create a virtual environment
# - Install all dependencies
# - Download required models
# - Set up configuration files
```

### Option 2: Manual Setup

```bash
# 1. Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On macOS/Linux
# or
venv\Scripts\activate     # On Windows

# 2. Install dependencies
pip install -r requirements.txt

# 3. Download spaCy model
python -m spacy download en_core_web_lg

# 4. Set up environment variables
cp .env.example .env
# Edit .env and add your API keys
```

## 🔑 Configuration

Edit the `.env` file to configure DataShield:

```bash
# Required for production
SECRET_KEY=your-secret-key-here
ENCRYPTION_KEY=your-encryption-key-here

# Optional: Add your LLM API keys
OPENAI_API_KEY=sk-your-openai-key
ANTHROPIC_API_KEY=sk-ant-your-anthropic-key

# Optional: Database connection
DATABASE_URL=postgresql://user:pass@localhost/datashield
```

## 🚀 Running DataShield LLM

### Option 1: Run the Demo Script

```bash
python quickstart.py
```

This runs a quick demonstration showing:
- Healthcare data protection
- Financial data masking
- Output filtering
- Risk assessment

### Option 2: Run the Full API Server

```bash
# Start the backend server
python backend/main.py

# The API will be available at: http://localhost:8000
```

Then open `frontend/index.html` in your browser to see the web interface.

### Option 3: Use as a Python Library

```bash
python examples/usage_examples.py
```

This shows how to use DataShield LLM components programmatically.

## 📡 Testing the API

Once the server is running, test it:

```bash
# In a new terminal
python examples/test_api.py
```

Or use curl:

```bash
# Health check
curl http://localhost:8000/health

# Analyze text for sensitive data
curl -X POST "http://localhost:8000/api/v1/analyze?text=My email is test@example.com"

# Full protected LLM request
curl -X POST http://localhost:8000/api/v1/process \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "My SSN is 123-45-6789. Can you help?",
    "user_id": "user_123",
    "llm_provider": "openai"
  }'
```

## 📚 Project Structure

```
datashield-llm/
├── backend/               # Core backend code
│   ├── main.py           # FastAPI application entry point
│   ├── services/         # Privacy protection services
│   │   ├── data_detection.py          # Presidio-based detection
│   │   ├── embedding_sanitization.py  # Encryption & sanitization
│   │   ├── output_filtering.py        # Risk assessment
│   │   ├── audit_logging.py           # Secure logging
│   │   └── llm_integration.py         # OpenAI/Claude integration
│   ├── models/           # Data models and schemas
│   └── utils/            # Helper functions
├── frontend/             # Web interface
│   └── index.html        # Product landing page
├── config/               # Configuration files
│   └── config.yaml       # Application settings
├── examples/             # Usage examples
│   ├── quickstart.py     # Quick demo
│   ├── usage_examples.py # Library usage
│   └── test_api.py       # API tests
├── logs/                 # Audit logs (auto-generated)
├── requirements.txt      # Python dependencies
├── .env.example          # Environment template
└── README.md             # Documentation
```

## 🎯 Key Features Demonstrated

### 1. Context-Aware Data Detection
- Detects 15+ types of sensitive entities
- Uses Microsoft Presidio (open source)
- Custom pattern support

### 2. Embedding Sanitization
- AES-256 encryption
- Noise injection to prevent reconstruction
- Maintains semantic similarity

### 3. Output Filtering
- Real-time risk assessment
- Dynamic filtering based on risk threshold
- Prevents data leakage in LLM responses

### 4. Encrypted Audit Logging
- All requests logged securely
- Role-based access control
- Compliance-ready audit trail

## 🔄 Workflow

```
User Input → DataShield Detection → Masked Prompt → LLM Processing
                                                           ↓
Secure Audit Log ← Output Filter ← Risk Assessment ← LLM Response
```

## 🎓 Next Steps

1. **Explore the Examples**
   ```bash
   python examples/usage_examples.py
   ```

2. **Customize Detection Rules**
   - Edit `config/config.yaml`
   - Add custom patterns for your domain

3. **Integrate with Your Application**
   - Use the REST API endpoints
   - Or import as a Python library

4. **Set Up Production Environment**
   - Configure proper encryption keys
   - Set up PostgreSQL for audit logs
   - Enable RBAC for multi-user access

## 📖 API Documentation

Once the server is running, visit:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## 🐛 Troubleshooting

### Import Errors
```bash
# Make sure you're in the project root and virtual environment is activated
source venv/bin/activate
export PYTHONPATH="${PYTHONPATH}:$(pwd)"
```

### spaCy Model Missing
```bash
python -m spacy download en_core_web_lg
```

### Port Already in Use
```bash
# Change the port in .env
PORT=8001
```

## 💡 Use Cases

- **Healthcare**: HIPAA-compliant AI assistants
- **Finance**: PCI-DSS compliant transaction processing
- **Legal**: Attorney-client privilege protection
- **Defense**: Classified information handling
- **Enterprise**: General sensitive data protection

## 🤝 Contributing

This is a demo project showing the core concepts of AI privacy protection. Feel free to:
- Add custom entity recognizers
- Implement additional LLM providers
- Enhance the web interface
- Add more comprehensive testing

## 📄 License

MIT License - Feel free to use and modify!

## 🙋 Need Help?

- Check `examples/` for usage patterns
- Read `README.md` for full documentation
- Review `config/config.yaml` for all settings

---

**Ready to protect your AI?** Start with `python quickstart.py` and see the magic happen! 🛡️
