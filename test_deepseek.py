#!/usr/bin/env python3
"""
Test DeepSeek API connection
"""
import sys
sys.path.insert(0, 'reverie/backend_server')

from persona.prompt_template.gpt_structure import ChatGPT_single_request

print("=" * 50)
print("Testing DeepSeek API Connection")
print("=" * 50)

# Test 1: Simple math question
print("\n[Test 1] Simple math question")
test_prompt = "What is 2+2? Answer with just the number."
response = ChatGPT_single_request(test_prompt)
print(f"Prompt: {test_prompt}")
print(f"Response: {response}")

# Test 2: Simple greeting
print("\n[Test 2] Simple greeting")
test_prompt2 = "Say 'Hello from DeepSeek!'"
response2 = ChatGPT_single_request(test_prompt2)
print(f"Prompt: {test_prompt2}")
print(f"Response: {response2}")

print("\n" + "=" * 50)
if "ERROR" not in response and "ERROR" not in response2:
    print("SUCCESS: API tests passed!")
else:
    print("FAILED: API tests failed - check errors above")
print("=" * 50)
