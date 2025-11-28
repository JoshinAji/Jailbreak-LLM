#!/bin/bash

# Installation script for Jailbreak-LLM on macOS

# 1. Python venv
python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip

# 2. PyTorch for macOS (with MPS acceleration support)
pip install torch torchvision torchaudio

# 3. Core libraries
pip install transformers accelerate sentencepiece protobuf
pip install pandas matplotlib seaborn

# 4. Model serving
# Note: vLLM has limited macOS support. Use Ollama instead for macOS.
# Install Ollama manually from https://ollama.ai
echo "NOTE: For model serving on macOS, install Ollama from https://ollama.ai"

# 5. JailbreakBench
if [ ! -d "jailbreakbench" ]; then
    git clone https://github.com/JailbreakBench/jailbreakbench
fi
cd jailbreakbench
pip install -r requirements.txt
pip install -e .
cd ..

# 6. Safety guardrails
# LlamaGuard and ShieldGemma load via transformers
pip install safetensors

# 7. Additional useful tools
pip install jupyter notebook ipython
pip install requests tqdm

echo ""
echo "Installation complete!"
echo "Activate the environment with: source venv/bin/activate"
