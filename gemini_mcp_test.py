
import os
import asyncio
import sys

from dotenv import load_dotenv
from google import genai
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


async def main():

    server_params = StdioServerParameters(
        command=sys.executable,
        args=["mcp_server.py"]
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

            response = await chat.send_message(
                "Check the status of insurance claim CLAIM-999 using the available tool. Then explain the result briefly."
            )

            print("\nGemini response:")
            print(response.text)


asyncio.run(main())
