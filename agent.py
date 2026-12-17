from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver

from langchain_groq import ChatGroq

llm = ChatGroq(
    model = "openai/gpt-oss-120b",
    temperature = 0,
    max_retries = 2
)

# Create an agent with Checkpointer Memory 
memory = InMemorySaver()
helpfull_assistant = create_agent(
    model = llm,
    tools = [],
    system_prompt = "You are a helpful assistant",
    checkpointer = memory
)