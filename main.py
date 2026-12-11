from dotenv import load_dotenv
from pydantic import BaseModel
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import create_agent
from tools import search_tool, wiki_tool, save_tool

load_dotenv()


class ResearchResponse(BaseModel):
    topic: str
    summary: str
    sources: list[str]
    tools_used: list[str]


llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite") 
tools = [search_tool, wiki_tool, save_tool]

agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt=(
        "You are a research assistant that helps generate a research paper. "
        "Answer the user's query and use the necessary tools."
        "Always finish by calling save_tool with a short summary of your findings."
    ),
    response_format=ResearchResponse,
)

history = []

while True:
    query = input("\nWhat can I help you research? (type 'quit' to exit) ")
    if query.lower() in ("quit", "exit"):
        break

    history.append({"role": "user", "content": query})
    result = agent.invoke({"messages": history})
    history = result["messages"]  

    
    for m in result["messages"]:
        if m.type == "ai" and m.tool_calls:
            for call in m.tool_calls:
                print("Tool used:", call["name"], call["args"])

    response = result["structured_response"]
    print("\nTopic:", response.topic)
    print("Summary:", response.summary)
    print("Sources:", response.sources)
    print("Tools used:", response.tools_used)

