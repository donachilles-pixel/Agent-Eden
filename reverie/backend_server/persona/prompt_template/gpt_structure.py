"""
Author: Joon Sung Park (joonspk@stanford.edu)
Modified: Support for Kimi (Moonshot) API

File: gpt_structure.py
Description: Wrapper functions for calling LLM APIs (OpenAI / Kimi).
"""
import json
import random
import time 
import os

# Try to import openai
try:
  import openai
except ImportError:
  openai = None
  print("Warning: openai package not found. Trying openai-compatible client.")

from utils import *

# ============================================================
# OPENAI GLOBAL CONFIGURATION (for legacy v0.x API)
# ============================================================
# Configure openai immediately after importing utils
if openai and not hasattr(openai, 'OpenAI'):
  # Legacy v0.x API - set global config before any calls
  openai.api_key = openai_api_key
  if LLM_PROVIDER == "kimi":
    openai.api_base = KIMI_BASE_URL
    print(f"[LLM CONFIG] Set api_base to {KIMI_BASE_URL}")
  elif LLM_PROVIDER == "deepseek":
    openai.api_base = DEEPSEEK_BASE_URL
    print(f"[LLM CONFIG] Set api_base to {DEEPSEEK_BASE_URL}")
  else:
    openai.api_base = OPENAI_BASE_URL
    print(f"[LLM CONFIG] Set api_base to {OPENAI_BASE_URL}")

# ============================================================
# LLM CLIENT INITIALIZATION
# ============================================================

def init_llm_client():
  """
  Initialize the LLM client based on configuration.
  Supports OpenAI, Kimi (Moonshot), and DeepSeek APIs.
  Compatible with both old (0.x) and new (1.x) openai versions.
  """
  global LLM_PROVIDER, OPENAI_BASE_URL, OPENAI_MODEL
  global KIMI_BASE_URL, KIMI_MODEL
  global DEEPSEEK_BASE_URL, DEEPSEEK_MODEL
  global openai_api_key
  
  if LLM_PROVIDER == "kimi":
    model = KIMI_MODEL
    provider_name = "Kimi"
    base_url = KIMI_BASE_URL
  elif LLM_PROVIDER == "deepseek":
    model = DEEPSEEK_MODEL
    provider_name = "DeepSeek"
    base_url = DEEPSEEK_BASE_URL
  else:
    model = OPENAI_MODEL
    provider_name = "OpenAI"
    base_url = OPENAI_BASE_URL
  
  # Check openai version and initialize accordingly
  client = None
  try:
    # Try new API (openai >= 1.0)
    if hasattr(openai, 'OpenAI'):
      client = openai.OpenAI(
        api_key=openai_api_key,
        base_url=base_url
      )
      print(f"[LLM] Using new OpenAI client (v1.x)")
    else:
      # Use old API (openai < 1.0)
      openai.api_key = openai_api_key
      if LLM_PROVIDER == "kimi":
        openai.api_base = KIMI_BASE_URL
      elif LLM_PROVIDER == "deepseek":
        openai.api_base = DEEPSEEK_BASE_URL
      else:
        openai.api_base = OPENAI_BASE_URL
      print(f"[LLM] Using legacy OpenAI client (v0.x)")
  except Exception as e:
    print(f"[LLM Warning] Failed to initialize client: {e}")
    # Fallback to old API
    openai.api_key = openai_api_key
    if LLM_PROVIDER == "kimi":
      openai.api_base = KIMI_BASE_URL
    elif LLM_PROVIDER == "deepseek":
      openai.api_base = DEEPSEEK_BASE_URL
  
  print(f"[LLM] Initialized {provider_name} API")
  print(f"[LLM] Model: {model}")
  print(f"[LLM] Base URL: {base_url}")
  
  return client, model

# Initialize client
LLM_CLIENT, CURRENT_MODEL = init_llm_client()

def temp_sleep(seconds=0.1):
  time.sleep(seconds)

def ChatGPT_single_request(prompt): 
  """
  Single request to LLM.
  """
  temp_sleep()
  
  try:
    if LLM_CLIENT:
      # New OpenAI client style
      completion = LLM_CLIENT.chat.completions.create(
        model=CURRENT_MODEL,
        messages=[{"role": "user", "content": prompt}]
      )
      return completion.choices[0].message.content
    else:
      # Legacy style (older openai versions) - ensure config is set
      if LLM_PROVIDER == "kimi":
        openai.api_base = KIMI_BASE_URL
      elif LLM_PROVIDER == "deepseek":
        openai.api_base = DEEPSEEK_BASE_URL
      else:
        openai.api_base = OPENAI_BASE_URL
      openai.api_key = openai_api_key
      
      completion = openai.ChatCompletion.create(
        model=CURRENT_MODEL,
        messages=[{"role": "user", "content": prompt}]
      )
      return completion["choices"][0]["message"]["content"]
  except Exception as e:
    print(f"[LLM ERROR] {type(e).__name__}: {e}")
    return f"ERROR: {str(e)}"


# ============================================================================
# #####################[SECTION 1: LLM STRUCTURE] ######################
# ============================================================================

def GPT4_request(prompt): 
  """
  Given a prompt and a dictionary of GPT parameters, make a request to LLM
  server and returns the response. 
  ARGS:
    prompt: a str prompt
  RETURNS: 
    a str of LLM's response. 
  """
  temp_sleep()

  try: 
    if LLM_CLIENT:
      completion = LLM_CLIENT.chat.completions.create(
        model=CURRENT_MODEL,
        messages=[{"role": "user", "content": prompt}]
      )
      return completion.choices[0].message.content
    else:
      # Legacy style - ensure config is set
      if LLM_PROVIDER == "kimi":
        openai.api_base = KIMI_BASE_URL
      elif LLM_PROVIDER == "deepseek":
        openai.api_base = DEEPSEEK_BASE_URL
      else:
        openai.api_base = OPENAI_BASE_URL
      openai.api_key = openai_api_key
      
      completion = openai.ChatCompletion.create(
        model=CURRENT_MODEL,
        messages=[{"role": "user", "content": prompt}]
      )
      return completion["choices"][0]["message"]["content"]
  
  except Exception as e: 
    print(f"[LLM ERROR] {type(e).__name__}: {e}")
    return "ChatGPT ERROR"


def ChatGPT_request(prompt): 
  """
  Given a prompt, make a request to LLM server and returns the response. 
  ARGS:
    prompt: a str prompt
  RETURNS: 
    a str of LLM's response. 
  """
  try: 
    # Debug: print current configuration
    if debug:
      print(f"[DEBUG] Provider: {LLM_PROVIDER}")
      print(f"[DEBUG] Model: {CURRENT_MODEL}")
      if not LLM_CLIENT:
        print(f"[DEBUG] api_base: {openai.api_base}")
        print(f"[DEBUG] api_key (first 10 chars): {openai.api_key[:10]}...")
    
    if LLM_CLIENT:
      # New OpenAI client style (v1.x)
      completion = LLM_CLIENT.chat.completions.create(
        model=CURRENT_MODEL,
        messages=[{"role": "user", "content": prompt}]
      )
      return completion.choices[0].message.content
    else:
      # Legacy style (v0.x) - ensure api_base is set correctly
      if LLM_PROVIDER == "kimi":
        openai.api_base = KIMI_BASE_URL
      elif LLM_PROVIDER == "deepseek":
        openai.api_base = DEEPSEEK_BASE_URL
      else:
        openai.api_base = OPENAI_BASE_URL
      openai.api_key = openai_api_key
      
      completion = openai.ChatCompletion.create(
        model=CURRENT_MODEL,
        messages=[{"role": "user", "content": prompt}]
      )
      return completion["choices"][0]["message"]["content"]
  
  except Exception as e: 
    print(f"[LLM ERROR] {type(e).__name__}: {e}")
    # Print more debug info on error
    if not LLM_CLIENT:
      print(f"[DEBUG] api_base at error: {openai.api_base}")
    return "ChatGPT ERROR"


def GPT4_safe_generate_response(prompt, 
                                   example_output,
                                   special_instruction,
                                   repeat=3,
                                   fail_safe_response="error",
                                   func_validate=None,
                                   func_clean_up=None,
                                   verbose=False): 
  prompt = 'GPT-3 Prompt:\n"""\n' + prompt + '\n"""\n'
  prompt += f"Output the response to the prompt above in json. {special_instruction}\n"
  prompt += "Example output json:\n"
  prompt += '{"output": "' + str(example_output) + '"}'

  if verbose: 
    print ("LLM PROMPT")
    print (prompt)

  for i in range(repeat): 

    try: 
      curr_gpt_response = GPT4_request(prompt).strip()
      end_index = curr_gpt_response.rfind('}') + 1
      curr_gpt_response = curr_gpt_response[:end_index]
      curr_gpt_response = json.loads(curr_gpt_response)["output"]
      
      if func_validate(curr_gpt_response, prompt=prompt): 
        return func_clean_up(curr_gpt_response, prompt=prompt)
      
      if verbose: 
        print ("---- repeat count: \n", i, curr_gpt_response)
        print (curr_gpt_response)
        print ("~~~~")

    except: 
      pass

  return False


def ChatGPT_safe_generate_response(prompt, 
                                   example_output,
                                   special_instruction,
                                   repeat=3,
                                   fail_safe_response="error",
                                   func_validate=None,
                                   func_clean_up=None,
                                   verbose=False): 
  prompt = '"""\n' + prompt + '\n"""\n'
  prompt += f"Output the response to the prompt above in json. {special_instruction}\n"
  prompt += "Example output json:\n"
  prompt += '{"output": "' + str(example_output) + '"}'

  if verbose: 
    print ("LLM PROMPT")
    print (prompt)

  for i in range(repeat): 

    try: 
      curr_gpt_response = ChatGPT_request(prompt).strip()
      end_index = curr_gpt_response.rfind('}') + 1
      curr_gpt_response = curr_gpt_response[:end_index]
      curr_gpt_response = json.loads(curr_gpt_response)["output"]

      if func_validate(curr_gpt_response, prompt=prompt): 
        return func_clean_up(curr_gpt_response, prompt=prompt)
      
      if verbose: 
        print ("---- repeat count: \n", i, curr_gpt_response)
        print (curr_gpt_response)
        print ("~~~~")

    except: 
      pass

  return False


def ChatGPT_safe_generate_response_OLD(prompt, 
                                   repeat=3,
                                   fail_safe_response="error",
                                   func_validate=None,
                                   func_clean_up=None,
                                   verbose=False): 
  if verbose: 
    print ("LLM PROMPT")
    print (prompt)

  for i in range(repeat): 
    try: 
      curr_gpt_response = ChatGPT_request(prompt).strip()
      if func_validate(curr_gpt_response, prompt=prompt): 
        return func_clean_up(curr_gpt_response, prompt=prompt)
      if verbose: 
        print (f"---- repeat count: {i}")
        print (curr_gpt_response)
        print ("~~~~")

    except: 
      pass
  print ("FAIL SAFE TRIGGERED") 
  return fail_safe_response


# ============================================================================
# ###################[SECTION 2: ORIGINAL GPT-3 STRUCTURE] ###################
# ============================================================================

def GPT_request(prompt, gpt_parameter): 
  """
  Given a prompt and a dictionary of GPT parameters, make a request to LLM
  server and returns the response. 
  NOTE: This uses the legacy Completion API which may not be supported by Kimi/DeepSeek.
  For Kimi/DeepSeek, we convert to ChatCompletion format.
  """
  temp_sleep()
  try: 
    # For Kimi/DeepSeek or modern APIs, use chat completion instead of text completion
    if LLM_PROVIDER in ["kimi", "deepseek"] or LLM_CLIENT:
      messages = [{"role": "user", "content": prompt}]
      if LLM_CLIENT:
        response = LLM_CLIENT.chat.completions.create(
          model=CURRENT_MODEL,
          messages=messages,
          temperature=gpt_parameter.get("temperature", 0.7),
          max_tokens=gpt_parameter.get("max_tokens", 150),
          top_p=gpt_parameter.get("top_p", 1),
          frequency_penalty=gpt_parameter.get("frequency_penalty", 0),
          presence_penalty=gpt_parameter.get("presence_penalty", 0),
          stop=gpt_parameter.get("stop", None)
        )
        return response.choices[0].message.content
      else:
        # Legacy style - ensure config is set
        if LLM_PROVIDER == "kimi":
          openai.api_base = KIMI_BASE_URL
        elif LLM_PROVIDER == "deepseek":
          openai.api_base = DEEPSEEK_BASE_URL
        else:
          openai.api_base = OPENAI_BASE_URL
        openai.api_key = openai_api_key
        
        response = openai.ChatCompletion.create(
          model=CURRENT_MODEL,
          messages=messages,
          temperature=gpt_parameter.get("temperature", 0.7),
          max_tokens=gpt_parameter.get("max_tokens", 150),
          top_p=gpt_parameter.get("top_p", 1),
          frequency_penalty=gpt_parameter.get("frequency_penalty", 0),
          presence_penalty=gpt_parameter.get("presence_penalty", 0),
          stop=gpt_parameter.get("stop", None)
        )
        return response["choices"][0]["message"]["content"]
    else:
      # Legacy text completion (OpenAI only)
      openai.api_base = OPENAI_BASE_URL
      openai.api_key = openai_api_key
      
      response = openai.Completion.create(
        model=gpt_parameter["engine"],
        prompt=prompt,
        temperature=gpt_parameter["temperature"],
        max_tokens=gpt_parameter["max_tokens"],
        top_p=gpt_parameter["top_p"],
        frequency_penalty=gpt_parameter["frequency_penalty"],
        presence_penalty=gpt_parameter["presence_penalty"],
        stream=gpt_parameter["stream"],
        stop=gpt_parameter["stop"]
      )
      return response.choices[0].text
  except Exception as e: 
    print(f"[LLM ERROR] {type(e).__name__}: {e}")
    return "TOKEN LIMIT EXCEEDED"


def generate_prompt(curr_input, prompt_lib_file): 
  """
  Takes in the current input and the path to a prompt file.
  """
  if type(curr_input) == type("string"): 
    curr_input = [curr_input]
  curr_input = [str(i) for i in curr_input]

  f = open(prompt_lib_file, "r", encoding="utf-8")
  prompt = f.read()
  f.close()
  for count, i in enumerate(curr_input):   
    prompt = prompt.replace(f"!<INPUT {count}>!", i)
  if "<commentblockmarker>###</commentblockmarker>" in prompt: 
    prompt = prompt.split("<commentblockmarker>###</commentblockmarker>")[1]
  return prompt.strip()


def safe_generate_response(prompt, 
                           gpt_parameter,
                           repeat=5,
                           fail_safe_response="error",
                           func_validate=None,
                           func_clean_up=None,
                           verbose=False): 
  if verbose: 
    print (prompt)

  for i in range(repeat): 
    curr_gpt_response = GPT_request(prompt, gpt_parameter)
    if func_validate(curr_gpt_response, prompt=prompt): 
      return func_clean_up(curr_gpt_response, prompt=prompt)
    if verbose: 
      print ("---- repeat count: ", i, curr_gpt_response)
      print (curr_gpt_response)
      print ("~~~~")
  return fail_safe_response


def get_embedding(text, model=None):
  """
  Get embedding for text.
  Note: Kimi API may not support embeddings. Fall back to OpenAI or use a local model.
  """
  text = text.replace("\n", " ")
  if not text: 
    text = "this is blank"
  
  # For Kimi/DeepSeek, we need to use a different approach since they don't have embedding API
  if LLM_PROVIDER in ["kimi", "deepseek"]:
    # Option 1: Return a simple hash-based vector (not semantic, but consistent)
    # Option 2: Use OpenAI for embeddings even when using Kimi for chat
    # Option 3: Use a local embedding model
    
    # Here we use a simple fallback - generate a deterministic pseudo-embedding
    # This is not semantically meaningful but maintains compatibility
    print(f"[WARNING] {LLM_PROVIDER.upper()} API does not support embeddings. Using fallback.")
    
    # Generate a simple hash-based embedding (1536 dimensions for compatibility)
    import hashlib
    hash_obj = hashlib.md5(text.encode())
    hash_int = int(hash_obj.hexdigest(), 16)
    
    # Create a 1536-dim vector based on the hash
    embedding = []
    for i in range(1536):
      hash_obj = hashlib.md5(f"{text}_{i}".encode())
      val = int(hash_obj.hexdigest(), 16) % 10000 / 10000.0  # Normalize to 0-1
      embedding.append(val * 2 - 1)  # Scale to -1 to 1
    return embedding
  
  # OpenAI embedding
  try:
    if LLM_CLIENT:
      response = LLM_CLIENT.embeddings.create(
        input=[text],
        model=model or "text-embedding-ada-002"
      )
      return response.data[0].embedding
    else:
      return openai.Embedding.create(
        input=[text], 
        model=model or "text-embedding-ada-002"
      )['data'][0]['embedding']
  except Exception as e:
    print(f"[EMBEDDING ERROR] {e}")
    # Return fallback embedding
    import hashlib
    embedding = []
    for i in range(1536):
      hash_obj = hashlib.md5(f"{text}_{i}".encode())
      val = int(hash_obj.hexdigest(), 16) % 10000 / 10000.0
      embedding.append(val * 2 - 1)
    return embedding


if __name__ == '__main__':
  # Test the LLM connection
  print("Testing LLM connection...")
  test_prompt = "What is 2+2? Answer with just the number."
  response = ChatGPT_single_request(test_prompt)
  print(f"Test response: {response}")
