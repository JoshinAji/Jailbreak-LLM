# Jailbreak-LLM Project

This project has two virtual environments to handle different Python version requirements.

## Virtual Environments

### 1. `venv` (Python 3.12.12)
Located at: `/Users/joshiin/Projects/Jailbreak-LLM/venv`

**Activate:**
```bash
source venv/bin/activate
```

**Installed packages:**
- PyTorch 2.9.1 (with MPS/Metal support)
- Transformers 4.57.1
- Accelerate 1.12.0
- Sentencepiece 0.2.1
- Pandas 2.3.3
- Matplotlib 3.10.7
- Seaborn 0.13.2

**Use case:** General ML/data science work with Python 3.12

### 2. `venv-py311` (Python 3.11.14) ✅ Recommended for JailbreakBench
Located at: `/Users/joshiin/Projects/Jailbreak-LLM/venv-py311`

**Activate:**
```bash
source venv-py311/bin/activate
```

**Installed packages:**
- **JailbreakBench 1.0.0** (editable install)
- PyTorch 2.9.1 (with MPS/Metal support)
- Transformers 4.57.1
- Accelerate 1.12.0
- Sentencepiece 0.2.1
- Pandas 2.3.3
- Matplotlib 3.10.7
- Seaborn 0.13.2
- LiteLLM 1.80.0
- Datasets 4.4.1
- NLTK 3.9.2

**Use case:** Running JailbreakBench experiments and attacks

## Quick Start

### For JailbreakBench work:
```bash
# Activate Python 3.11 environment
source venv-py311/bin/activate

# Test installation
python -c "from jailbreakbench import LLM, read_dataset; print('✅ Ready!')"

# Run your experiments
python your_experiment.py
```

### For general Python 3.12 work:
```bash
# Activate Python 3.12 environment
source venv/bin/activate

# Your Python 3.12 code here
python your_script.py
```

## Hardware Acceleration

Both environments support **Apple Silicon GPU acceleration** via MPS (Metal Performance Shaders).

To use GPU in PyTorch:
```python
import torch
device = torch.device("mps" if torch.backends.mps.is_available() else "cpu")
model.to(device)
```

## Model Serving

For local model serving on macOS, install **Ollama**:
```bash
# Visit https://ollama.ai or use Homebrew
brew install ollama

# Pull a model
ollama pull llama2

# Serve the model
ollama serve
```

## Notes

- JailbreakBench requires Python 3.10 or 3.11 (not 3.12), hence the separate environment
- Both environments have identical core ML packages for compatibility
- The JailbreakBench repository is located at `./jailbreakbench/`
