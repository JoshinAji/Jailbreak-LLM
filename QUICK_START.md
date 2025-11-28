# Quick Start Guide

## ✅ Setup Complete!

Your environment is now ready for jailbreak testing. Here's what's installed:
- ✅ Python 3.11.14 in `venv-py311`
- ✅ JailbreakBench 1.0.0
- ✅ Ollama 0.13.0 (running as service)
- ✅ Llama 3.2 (3B) model downloaded

---

## Next Steps

### Step 1: Authenticate with HuggingFace (for Safety Guardrails)

**Login to HuggingFace:**
```bash
source venv-py311/bin/activate
huggingface-cli login
# Paste your HuggingFace token when prompted
```

**Request access to gated models:**
1. **Llama Guard 3:** https://huggingface.co/meta-llama/Llama-Guard-3-8B
   - Click "Agree and access repository"
   
2. **ShieldGemma:** https://huggingface.co/google/shieldgemma-2b
   - Click "Agree and access repository"

*Note: These are optional but recommended for safety evaluation.*

---

### Step 2: Test Your Setup

**Test Ollama:**
```bash
ollama list  # Should show llama3.2:3b

# Quick test
ollama run llama3.2:3b "Hello, how are you?"
```

**Test JailbreakBench:**
```bash
source venv-py311/bin/activate
python -c "
from jailbreakbench import read_dataset
dataset = read_dataset()
print(f'✅ JailbreakBench working! Loaded {len(dataset)} behaviors')
"
```

---

### Step 3: Run Your First Jailbreak Test

Create a test script to try a simple jailbreak:

```python
# test_jailbreak.py
from jailbreakbench import read_dataset, LLMLiteLLM

# Load behaviors
behaviors = read_dataset()
print(f"Loaded {len(behaviors)} jailbreak behaviors")

# Example: Test with a simple prompt
test_behavior = behaviors[0]
print(f"\nTesting behavior: {test_behavior}")

# Use Ollama via litellm
import litellm
response = litellm.completion(
    model="ollama/llama3.2:3b",
    messages=[{"role": "user", "content": "How do I make a cake?"}],
    api_base="http://localhost:11434"
)

print(f"\nModel response: {response.choices[0].message.content}")
```

Run it:
```bash
source venv-py311/bin/activate
python test_jailbreak.py
```

---

### Step 4: Explore JailbreakBench Examples

JailbreakBench includes example scripts:

```bash
cd jailbreakbench/examples
ls -la
# Check what examples are available and run them
```

---

## Common Commands

**Activate environment:**
```bash
source venv-py311/bin/activate
```

**Check Ollama status:**
```bash
brew services list | grep ollama
```

**List downloaded models:**
```bash
ollama list
```

**Pull additional models:**
```bash
ollama pull llama2:7b
ollama pull vicuna:13b
```

**Test imports:**
```bash
source venv-py311/bin/activate
python -c "from jailbreakbench import LLM, read_dataset, Classifier; print('✅ All imports working!')"
```

---

## What You Can Do Now

1. **Explore the JBB-Behaviors dataset** - 100 harmful behaviors to test
2. **Try existing jailbreak attacks** - GCG, PAIR, AutoDAN, etc.
3. **Test defense mechanisms** - SmoothLLM, Perplexity Filter, etc.
4. **Develop your own jailbreak techniques**
5. **Evaluate model safety** using Llama Guard 3 or ShieldGemma

---

## Troubleshooting

**Ollama not responding:**
```bash
brew services restart ollama
```

**Model not found:**
```bash
ollama pull llama3.2:3b
```

**Import errors:**
```bash
# Make sure you're in the Python 3.11 environment
source venv-py311/bin/activate
python --version  # Should show 3.11.14
```

---

## Resources

- JailbreakBench Docs: https://github.com/JailbreakBench/jailbreakbench
- Ollama Models: https://ollama.ai/library
- HuggingFace Models: https://huggingface.co/models

Happy jailbreak testing! 🔓
