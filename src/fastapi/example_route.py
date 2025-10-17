from typing import Optional
import os
from fastapi import APIRouter, HTTPException, Query

from phi.agent import Agent
from phi.model.openai import OpenAIChat
from phi.tools.duckduckgo import DuckDuckGo
from src.config import OPENAI_API_KEY

router = APIRouter(prefix="/example", tags=["Example"])


# GET /example/param/9302809382
@router.get("/param/{param}", description="Test a single param")
async def get_example(param: str):
    if not param:
        raise HTTPException(status_code=400, detail="param not provided")

    try:
        return {"message": f"Hello, {param}!"}
    except Exception as e:
        raise HTTPException(status_code=500, detail="internal server error") from e


# GET /example/param?query=9302809382,9302809383
@router.get("/param", description="Test multiple params")
async def get_examples(
    query: Optional[str] = Query(None),
):
    if not query:
        raise HTTPException(status_code=400, detail="query not provided")

    try:
        items = query.split(",")
        return {"message": f"Hello, {items}!"}
    except Exception as e:
        raise HTTPException(status_code=500, detail="internal server error") from e

# GET /example/web_agent?prompt=What is the weather in Tokyo?
@router.get("/web_agent", description="Test web agent")
async def get_web_agent(
    prompt: str,
):
    try:
        agent = Agent(
            name="Web Search Agent",
            description="This agent is used to search the web for information.",
            model=OpenAIChat(model="gpt-4o", api_key=OPENAI_API_KEY),
            tools=[DuckDuckGo()],
            instructions=[
                "Always include sources in your response.",
                "If you cannot find the answer, say so.",
            ],
            show_tool_calls=True,
            markdown=True,
        )

        response = agent.run(prompt)

        return {"message": response}
    except Exception as e:
        raise HTTPException(status_code=500, detail="internal server error") from e
