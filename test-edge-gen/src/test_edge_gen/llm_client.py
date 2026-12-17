import os
from openai import OpenAI

client = OpenAI(
    api_key=os.getenv("LLM_API_KEY"),
    base_url=os.getenv("LLM_BASE_URL", "https://api.openai.com/v1"),
)

def generate_tests(func_info: dict, model: str = "gpt-4o-mini") -> str:
    prompt = f"""Generate pytest test cases for this function. Focus on edge cases.
Function:
{func_info['source']}

Rules:
- Output ONLY Python code, no markdown.
- Import the function from its module path.
- Use pytest.raises for exception cases.
- Test empty inputs, zero, negative, None, large values if applicable.
"""
    resp = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3,
    )
    return resp.choices[0].message.content