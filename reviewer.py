from openai import OpenAI
from config import OPENAI_API_KEY, MODEL

client = OpenAI(api_key=OPENAI_API_KEY)

def review_code(diff: str) -> str:
    prompt = f"""
你是一个严格的代码评审工程师，请对以下代码变更进行review：

要求：
1. 指出 bug
2. 性能问题
3. 代码规范问题
4. 安全隐患
5. 给出修改建议

代码diff：
{diff}
"""

    response = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2
    )

    return response.choices[0].message.content
