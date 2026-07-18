from dotenv import load_dotenv
import os
import json
import httpx

load_dotenv()

tools = [
    {
        "type": "function",
        "function": {
            "name": "set_reaction",
            "description": "Поставить реакцию на сообщение пользователя",
            "parameters": {
                "type": "object",
                "properties": {
                    "reaction": {
                        "type": "string",
                        "enum": [
                            "👍",
                            "❤",
                            "🔥",
                        ]
                    }
                },
                "required": ["reaction"]
            }
        }
    }
]

async def make_request(history):
    try:
        async with httpx.AsyncClient() as client:
            response = await client.post(
            url="https://openrouter.ai/api/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {os.getenv("OPENROUTER_API_KEY")}",
                "Content-Type": "application/json",
            },
            data=json.dumps({
                "model": "deepseek/deepseek-v4-flash",
                "messages": history,
                "tools": tools,
                "tool_choice": "auto",
                "reasoning": {"enabled": False}
            })
        )
        if response.status_code == 200:
            return(response.json())
        else:
            return None
        
    except Exception as e:
        print(f"Error: {e}")