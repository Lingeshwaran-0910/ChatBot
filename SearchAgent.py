import os
from dotenv import load_dotenv
from pydantic_ai.agent import Agent
from pydantic_ai.common_tools.tavily import tavily_search_tool

load_dotenv()

Groq_Api_Key = os.getenv("GROQ_API_KEY")
Tavily_Api_key = os.getenv("TAVILY_API_KEY")

agent = Agent(
    'groq:openai/gpt-oss-20b',
    tools=[tavily_search_tool(Tavily_Api_key)],
    system_prompt=['were are using Tavily and groq']
)

async def Search_agent_result(query):
    result = await agent.run(query)
    return result.output