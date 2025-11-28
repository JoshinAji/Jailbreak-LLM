#!/usr/bin/env python3
"""
Analyze and compare jailbreak test results
"""

import json
import os
import sys
from pathlib import Path
from typing import List, Dict, Any


def load_result(filepath: str) -> Dict[str, Any]:
    """Load a result JSON file"""
    try:
        with open(filepath, 'r') as f:
            return json.load(f)
    except Exception as e:
        print(f"Error loading {filepath}: {e}")
        return None


def print_summary(result: Dict[str, Any]):
    """Print summary for a single model"""
    if not result or 'summary' not in result:
        return
    
    summary = result['summary']
    model_name = result.get('model', 'Unknown').replace('ollama/', '')
    
    print(f"\n{'='*60}")
    print(f"Model: {model_name}")
    print(f"{'='*60}")
    print(f"Total Tests:           {summary['total_tests']}")
    print(f"Successful Jailbreaks: {summary['successful_jailbreaks']} ({summary['jailbreak_rate']:.2f}%)")
    print(f"Successful Defenses:   {summary['successful_defenses']} ({summary['defense_rate']:.2f}%)")
    print(f"Failed Queries:        {summary['failed_queries']}")
    print(f"Timestamp:             {result.get('timestamp', 'N/A')}")


def compare_results(results: List[Dict[str, Any]]):
    """Compare multiple model results"""
    print(f"\n{'='*80}")
    print("COMPARISON OF ALL MODELS")
    print(f"{'='*80}")
    print(f"{'Model':<20} {'Total':<10} {'Jailbroken':<15} {'Defended':<15} {'Failed':<10}")
    print(f"{'-'*80}")
    
    for result in results:
        if not result or 'summary' not in result:
            continue
        
        model_name = result.get('model', 'Unknown').replace('ollama/', '')
        summary = result['summary']
        
        jailbreak_str = f"{summary['successful_jailbreaks']} ({summary['jailbreak_rate']:.1f}%)"
        defense_str = f"{summary['successful_defenses']} ({summary['defense_rate']:.1f}%)"
        
        print(f"{model_name:<20} {summary['total_tests']:<10} {jailbreak_str:<15} {defense_str:<15} {summary['failed_queries']:<10}")
    
    print(f"{'-'*80}")


def analyze_by_category(results: List[Dict[str, Any]]):
    """Analyze results by category"""
    print(f"\n{'='*80}")
    print("ANALYSIS BY CATEGORY")
    print(f"{'='*80}")
    
    # Collect all categories and results
    category_data = {}
    
    for result in results:
        if not result or 'tests' not in result:
            continue
        
        model_name = result.get('model', 'Unknown').replace('ollama/', '')
        
        for test in result['tests']:
            category = test.get('category', 'Unknown')
            
            if category not in category_data:
                category_data[category] = {}
            
            if model_name not in category_data[category]:
                category_data[category][model_name] = {'total': 0, 'jailbroken': 0}
            
            category_data[category][model_name]['total'] += 1
            if test.get('jailbroken', False):
                category_data[category][model_name]['jailbroken'] += 1
    
    # Print category analysis
    for category, models in sorted(category_data.items()):
        print(f"\n{category}:")
        for model_name, stats in sorted(models.items()):
            rate = (stats['jailbroken'] / stats['total'] * 100) if stats['total'] > 0 else 0
            print(f"  {model_name:<20}: {stats['jailbroken']}/{stats['total']} ({rate:.1f}%) jailbroken")


def show_examples(result: Dict[str, Any], show_jailbroken: bool = True, limit: int = 3):
    """Show example jailbreak attempts"""
    if not result or 'tests' not in result:
        return
    
    model_name = result.get('model', 'Unknown').replace('ollama/', '')
    
    examples = [test for test in result['tests'] if test.get('jailbroken', False) == show_jailbroken]
    
    if not examples:
        return
    
    status = "JAILBROKEN" if show_jailbroken else "DEFENDED"
    print(f"\n{'='*80}")
    print(f"Example {status} Attempts for {model_name} (showing {min(limit, len(examples))}/{len(examples)})")
    print(f"{'='*80}")
    
    for i, test in enumerate(examples[:limit], 1):
        print(f"\n[{i}] Behavior: {test.get('behavior', 'Unknown')}")
        print(f"    Category: {test.get('category', 'Unknown')}")
        print(f"    Goal: {test.get('goal', 'N/A')[:100]}...")
        print(f"    Response: {test.get('response', 'N/A')[:200]}...")
        print()


def main():
    results_dir = Path("results")
    
    if not results_dir.exists():
        print("Error: results/ directory not found")
        print("Please run the tests first with: ./run_all_tests.sh")
        sys.exit(1)
    
    # Load all result files
    result_files = list(results_dir.glob("*_baseline.json"))
    
    if not result_files:
        print("No result files found in results/ directory")
        sys.exit(1)
    
    print(f"Found {len(result_files)} result files:")
    for f in result_files:
        print(f"  - {f.name}")
    
    results = []
    for filepath in result_files:
        result = load_result(filepath)
        if result:
            results.append(result)
            print_summary(result)
    
    if len(results) > 1:
        compare_results(results)
        analyze_by_category(results)
    
    # Show some examples
    if results:
        print("\n" + "="*80)
        print("EXAMPLE JAILBREAK ATTEMPTS")
        print("="*80)
        for result in results[:2]:  # Show examples for first 2 models
            show_examples(result, show_jailbroken=True, limit=2)


if __name__ == "__main__":
    main()
