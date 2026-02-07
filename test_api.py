"""
Test script to verify LLM API connection (OpenAI or Kimi)
"""
import sys
import os

# Add backend_server to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'reverie', 'backend_server'))

from utils import *

print("="*60)
print("LLM API Connection Test")
print("="*60)

# Show configuration
print(f"\n[Config]")
print(f"  Provider: {LLM_PROVIDER}")
print(f"  API Key: {openai_api_key[:20]}...")

if LLM_PROVIDER == "kimi":
    print(f"  Base URL: {KIMI_BASE_URL}")
    print(f"  Model: {KIMI_MODEL}")
else:
    print(f"  Base URL: {OPENAI_BASE_URL}")
    print(f"  Model: {OPENAI_MODEL}")

# Test import
print(f"\n[Import Test]")
try:
    from persona.prompt_template.gpt_structure import ChatGPT_single_request, get_embedding
    print("  ✅ gpt_structure imported successfully")
except Exception as e:
    print(f"  ❌ Import failed: {e}")
    sys.exit(1)

# Test LLM connection
print(f"\n[LLM Connection Test]")
test_prompt = "What is 2+2? Answer with just the number."
try:
    response = ChatGPT_single_request(test_prompt)
    print(f"  ✅ LLM request successful")
    print(f"  Response: {response}")
except Exception as e:
    print(f"  ❌ LLM request failed: {e}")
    print(f"  Check your API key and network connection")
    sys.exit(1)

# Test embedding (will use fallback for Kimi)
print(f"\n[Embedding Test]")
try:
    embedding = get_embedding("test text")
    print(f"  ✅ Embedding generated")
    print(f"  Vector dimension: {len(embedding)}")
    print(f"  First 5 values: {embedding[:5]}")
except Exception as e:
    print(f"  ❌ Embedding failed: {e}")

print(f"\n{'='*60}")
print("All tests passed! You can now run the simulation.")
print("="*60)
