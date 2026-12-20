import os
import sys
from pathlib import Path


from dotenv import load_dotenv
from google import genai
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


async def run_agent(message: str) -> str:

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

            response = await chat.send_message(message)

            return response.text