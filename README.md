# DataShield LLM

## Privacy Protection for AI Models

DataShield LLM is an enterprise-grade privacy protection solution that safeguards sensitive data throughout the AI pipeline.

## 🎯 Problem Statement

Enterprises using AI models face risks of exposing sensitive data through:
- Prompts sent to LLM APIs
- Logs stored in systems
- Vector embeddings that can be reconstructed

Existing privacy tools miss context — leaking confidential insights beyond simple PII.

## 💡 Solution

DataShield LLM uniquely protects sensitive information dynamically throughout the AI pipeline with:
- **Advanced context-aware masking** - AI-powered detection beyond simple PII
- **Encryption** - Secure embedding sanitization to prevent reconstruction attacks
- **Output control** - Dynamic privacy risk assessment before delivering results
- **Compliance** - Encrypted audit logs with role-based access

## 🏗️ Core Components

1. **Context-Aware Data Detection** - AI-powered sensitive data detection and masking using Presidio
2. **Embedding Sanitization** - Encryption to prevent data reconstruction attacks
3. **Output Filtering** - Dynamic privacy risk assessment before delivering results
4. **Encrypted Audit Logs** - Role-based access for compliance and traceability

## 🔄 Workflow

```
User Input → Context-Aware Scan & Mask → LLM Processing → Output Filtering → Secure Logging & Access Control
```

## 🛠️ Tech Stack

- **Backend**: Python with FastAPI
- **Privacy Libraries**: Presidio (open source)
- **Encryption**: AES-256
- **Architecture**: Cloud-native microservices
- **LLM Integration**: OpenAI/Claude API
- **Database**: PostgreSQL for audit logs

## 🚀 Use Cases

Enables safe AI adoption in sensitive sectors:
- Healthcare (HIPAA compliance)
- Finance (PCI-DSS compliance)
- Defense (classified information)
- Legal (attorney-client privilege)

## 📦 Installation

```bash
# Clone the repository
git clone <your-repo-url>
cd test

# Install dependencies
pip install -r requirements.txt

# Set up environment variables
cp .env.example .env

# Run the application
python backend/main.py
```

## 🔧 Configuration

Edit `config/config.yaml` to configure:
- Presidio settings
- Encryption keys
- LLM API keys
- Logging preferences

## 📖 Documentation

For detailed documentation, see the `docs/` folder.

## 🤝 Contributing

Contributions are welcome! Please read our contributing guidelines.

## 📄 License

MIT License
