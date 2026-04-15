from my_second_agent import agent
from google.adk import Runner
from google.adk.sessions import VertexAiSessionService
from google.genai import types
import asyncio

PROJECT_ID = "trusty-solution-405810"
LOCATION = "us-central1"

# Reasoning Engine full resource name from console
REASONING_ENGINE_ID = "projects/346268537809/locations/us-central1/reasoningEngines/4276634588874276864"

user_id = "alice"

session_service = VertexAiSessionService(
    project=PROJECT_ID,
    location=LOCATION
)

runner = Runner(
    agent=agent.root_agent,
    app_name=REASONING_ENGINE_ID,
    session_service=session_service
)

async def call_agent(query, session_id, user_id):
    content = types.Content(
        role="user",
        parts=[types.Part(text=query)]
    )

    async for event in runner.run_async(
        user_id=user_id,
        session_id=session_id,
        new_message=content):

        if event.is_final_response():
            print("Agent Response:", event.content.parts[0].text)

async def main():

    session = await session_service.create_session(
        app_name=REASONING_ENGINE_ID,
        user_id=user_id
    )

    await call_agent("Hello!", session.id, user_id)

asyncio.run(main())