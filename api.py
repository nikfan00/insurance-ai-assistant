import sys
from pathlib import Path

from pydantic import BaseModel, Field
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

import os
import json
import time
from fastapi import FastAPI, HTTPException
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

app = FastAPI()
class AgentRequest(BaseModel):
    message: str = Field(max_length=2000)

@app.post("/agent")
async def chat_with_agent(request: AgentRequest):

    if not request.message.strip():
        raise HTTPException(
            status_code=400,
            detail="Message cannot be empty."
        )

    try:
        server_params = StdioServerParameters(
            command=sys.executable,
            args=[str(Path(__file__).parent / "mcp_server.py")]
        )

        async with stdio_client(server_params) as (read, write):

            async with ClientSession(read, write) as session:

                await session.initialize()

                chat = client.aio.chats.create(
                    model="gemini-3.5-flash-lite",
                    config=genai.types.GenerateContentConfig(
                        tools=[session]
                    )
                )

                response = await chat.send_message(request.message)

                return {
                    "user_message": request.message,
                    "agent_response": response.text
                }

    except Exception as e:
        print("Agent error:", repr(e))

        raise HTTPException(
            status_code=503,
            detail="AI agent is temporarily unavailable."
        )

@app.get("/")
def home():
    return {"message": "Insurance AI Assistant is running!"}

@app.post("/claims")
def create_claim(description: str = ""):

    if not description.strip():
        raise HTTPException(
            status_code=400,
            detail="Claim description cannot be empty."
        )

    try:
        for attempt in range(3):
            try:
                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=f"""
                    Analyze this insurance claim:
                    {description}

                    Return ONLY valid JSON with these fields:
                    {{
                        "category": "insurance category",
                        "vehicle": "vehicle involved",
                        "damage": "description of damage"
                    }}
                    """
                )
                break

            except Exception as e:
                print(f"Attempt {attempt + 1} failed:", repr(e))

                if attempt == 2:
                    raise

                time.sleep(2 * (attempt + 1))
        
        ai_text = response.text.strip()

        if ai_text.startswith("```"):
            ai_text = ai_text.replace("```json", "").replace("```", "").strip()

        ai_data = json.loads(ai_text)
        return {
            "original_claim": description,
            "ai_analysis": ai_data
        }

    except Exception as e:
        print("Gemini error:", repr(e))

        raise HTTPException(
            status_code=503,
            detail="AI service is temporarily unavailable. Please try again."
        )