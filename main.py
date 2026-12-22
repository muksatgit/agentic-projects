import os

from dotenv import load_dotenv
load_dotenv()

from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_tavily import TavilySearch
# from langchain_openai import ChatOpenAI
from tavily import TavilyClient 


tavily_client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))




llm = ChatGoogleGenerativeAI(
    model=os.getenv("GEMINI_MODEL", "gemini-2.5-flash"),
    google_api_key=os.getenv("GOOGLE_API_KEY"),
)
# llm = ChatOpenAI(model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"))
tools = [TavilySearch()]
agent = create_agent(model=llm, tools=tools)


def main():
    print("Hello from search-agent!")
    result = agent.invoke(
        {"messages": [HumanMessage(content="Find three open position for Sr Engineering Manager in Stockholm?")]}
    )
    print(result["messages"][-1].content)


if __name__ == "__main__":
    main()
