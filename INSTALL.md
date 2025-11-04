# ⚡ Quick Install Guide

## The Issue You Encountered

You ran into build errors with `thinc` and `srsly` because:
- You're using Python 3.14 (very new!)
- Some packages don't have pre-built wheels for Python 3.14 yet
- These packages require C++ compilation which can be complex

## ✅ Solution: Simplified Installation

I've updated the project to work **without** requiring spaCy or compiled packages.

### Installation (3 Simple Steps)

```bash
# 1. Install core dependencies
pip3 install fastapi uvicorn pydantic pydantic-settings cryptography python-dotenv pyyaml requests aiohttp structlog

# 2. Install LLM APIs
pip3 install openai anthropic

# 3. Run the demo!
python3 quickstart.py
```

That's it! ✨

### What Changed?

1. **Removed spaCy dependency** - Was causing build issues
2. **Made Presidio optional** - Falls back to regex-based detection
3. **Simplified requirements.txt** - Only essential packages
4. **Regex-based fallback** - Detects common PII patterns without ML

### Current Detection Capabilities

Even without Presidio/spaCy, the system detects:
- ✅ Email addresses
- ✅ Phone numbers
- ✅ Social Security Numbers (SSN)
- ✅ Credit card numbers
- ✅ IP addresses

### Optional: Install Presidio (if you want ML-based detection)

If you want the full AI-powered detection with Presidio:

```bash
# Try installing Presidio (may work depending on your system)
pip3 install presidio-analyzer presidio-anonymizer

# If it works, you'll get better context-aware detection
# If it fails, no worries - regex fallback is already working!
```

### Verify Installation

```bash
# Test that everything works
python3 quickstart.py

# You should see the demo run successfully!
```

### Running the Full System

```bash
# Option 1: Run API server
python3 backend/main.py
# Server starts at http://localhost:8000

# Option 2: Run examples
python3 examples/usage_examples.py

# Option 3: Test API
python3 examples/test_api.py
```

### What Works Right Now ✅

- ✅ Data detection and masking (regex-based)
- ✅ Embedding sanitization (AES-256)
- ✅ Output filtering and risk scoring
- ✅ Encrypted audit logging
- ✅ LLM integration (OpenAI/Claude)
- ✅ Full REST API
- ✅ Web interface

### System Requirements

- Python 3.8+ (works with 3.14!)
- pip
- No C++ compiler needed!
- No spaCy models needed!

### Troubleshooting

**Problem:** `ModuleNotFoundError`
```bash
# Solution: Make sure you're in the project directory
cd /Users/sohammmm/test
export PYTHONPATH="${PYTHONPATH}:$(pwd)"
```

**Problem:** Port already in use
```bash
# Solution: Change the port
export PORT=8001
python3 backend/main.py
```

### Performance Note

The regex-based detection is:
- ⚡ Fast (no ML model loading)
- 💾 Lightweight (no large model files)
- ✅ Reliable (pattern-based matching)
- 🎯 Accurate for common PII types

For production with complex context-aware detection, you can:
1. Use a Docker container with pre-compiled Presidio
2. Use a different Python version (3.11 or 3.12)
3. Install build tools and compile manually

But for demos and most use cases, the current regex-based system works great!

---

**You're all set!** 🚀 Run `python3 quickstart.py` to see it in action.
