"""
Test file for LLM API
"""
import sys
sys.path.append('../../')

from persona.prompt_template.gpt_structure import ChatGPT_request

prompt = """
Character 1: Maria Lopez is working on her physics degree...
"""

print(ChatGPT_request(prompt))
