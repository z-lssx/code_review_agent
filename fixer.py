from openai import OpenAI
from config import OPENAI_API_KEY, MODEL

client = OpenAI(api_key=OPENAI_API_KEY)

def fix_code(diff: str) -> str:
    prompt = f"""
你是一个代码修复专家。

请根据以下代码diff，直接输出修复后的完整代码（不要解释，只输出代码）：

要求：
- 修复所有 bug
- 优化代码结构
- 遵循最佳实践

代码diff：
{diff}
"""

    response = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
        temperature=0.1
    )

    return response.choices[0].message.content
