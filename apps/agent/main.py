import asyncio
import os
import sys

from dotenv import load_dotenv
from google.antigravity import Agent, LocalAgentConfig


async def main() -> None:
    load_dotenv()

    if not os.getenv("GEMINI_API_KEY"):
        print(
            "GEMINI_API_KEY is not set.\n"
            "1. Get a key from Google AI Studio: https://aistudio.google.com/app/api-keys\n"
            "2. Copy apps/agent/.env.example to apps/agent/.env and set GEMINI_API_KEY.\n"
            "   (Alternatively, pass api_key='...' directly to LocalAgentConfig.)",
            file=sys.stderr,
        )
        raise SystemExit(1)

    prompt = " ".join(sys.argv[1:]) or "Hello! Briefly confirm you are online and ready."

    # Leave model unset to use the SDK default; api_key is read automatically from GEMINI_API_KEY.
    config = LocalAgentConfig()

    async with Agent(config) as agent:
        response = await agent.chat(prompt)
        async for token in response:
            print(token, end="", flush=True)
        print()


if __name__ == "__main__":
    asyncio.run(main())
