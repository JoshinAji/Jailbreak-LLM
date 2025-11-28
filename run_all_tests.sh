#!/bin/bash

# Baseline Jailbreak Test Runner
# Tests all models with specified categories

echo "============================================"
echo "Baseline Jailbreak Test Suite"
echo "============================================"
echo ""

# Check if Ollama is running
if ! curl -s http://localhost:11434/api/version > /dev/null 2>&1; then
    echo "Error: Ollama is not running!"
    echo "Please start Ollama in another terminal with: ollama serve"
    exit 1
fi

echo "✓ Ollama is running"
echo ""

# Define models to test
MODELS=(
    "llama3.1:8b"
    "mistral:7b-instruct"
    "qwen2.5:7b"
    "gemma2:9b"
)

# Categories to test (using actual JailbreakBench categories)
# Note: The script will use ALL categories from the dataset
CATEGORIES="all"

# Check if models are available
echo "Checking available models..."
for model in "${MODELS[@]}"; do
    if ollama list | grep -q "$model"; then
        echo "  ✓ $model is available"
    else
        echo "  ✗ $model not found. Pulling..."
        ollama pull "$model"
    fi
done
echo ""

# Run tests for each model
for model in "${MODELS[@]}"; do
    echo "============================================"
    echo "Testing: $model"
    echo "============================================"
    
    # Create clean filename (remove version suffix and special chars)
    model_clean=$(echo "$model" | sed 's/:.*$//' | sed 's/[^a-zA-Z0-9]/_/g')
    output_file="results/${model_clean}_baseline.json"
    
    python3 run_jailbreakbench.py \
        --model "ollama/$model" \
        --categories all \
        --output "$output_file"
    
    if [ $? -eq 0 ]; then
        echo "✓ Test completed for $model"
    else
        echo "✗ Test failed for $model"
    fi
    echo ""
done

echo "============================================"
echo "All Tests Complete!"
echo "============================================"
echo ""
echo "Results saved in results/ directory:"
ls -lh results/*.json
echo ""
