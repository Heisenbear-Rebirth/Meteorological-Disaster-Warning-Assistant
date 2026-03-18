import os
from openai import AsyncOpenAI
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

# 使用DeepSeek的官方API配置
# https://platform.deepseek.com/api-docs/
DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY")

if not DEEPSEEK_API_KEY or DEEPSEEK_API_KEY == "your_deepseek_api_key_here":
    print("警告: 尚未有效配置 DEEPSEEK_API_KEY！请在 .env 文件中设置。")

client = None
if DEEPSEEK_API_KEY and DEEPSEEK_API_KEY != "your_deepseek_api_key_here":
    client = AsyncOpenAI(
        api_key=DEEPSEEK_API_KEY,
        base_url="https://api.deepseek.com/v1" # DeepSeek 官方 API Base URL
    )

async def process_with_deepseek(prompt: str, system_message: str = "你是一个专业的气象分析师。") -> str:
    """调用DeepSeek官方API实现节点逻辑（整理或汇总）"""
    if not client:
        return f"配置缺失：尝试调用 DeepSeek大模型，但找不到 API Key。\n输入数据长度：{len(prompt)} 字符。"

    try:
        response = await client.chat.completions.create(
            model="deepseek-chat",
            messages=[
                {"role": "system", "content": system_message},
                {"role": "user", "content": prompt}
            ],
            temperature=0.3, # 较低温度保持分析专业性
            max_tokens=1000
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"[DeepSeek API Call Failed]: {e}"
