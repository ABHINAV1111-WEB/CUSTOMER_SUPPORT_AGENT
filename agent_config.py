from langchain.agents import Tool, AgentExecutor, create_openai_tools_agent
from langchain.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from tools import faq_tool, account_tool
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Initialize LLM
llm = ChatOpenAI(model="gpt-3.5-turbo")

# Define tools
tools = [
    Tool(
        name="FAQ",
        func=faq_tool.answer_faq,
        description="Use this tool to answer common banking questions"
    ),
    Tool(
        name="Account Info",
        func=account_tool.get_account_info,
        description="Use this tool to get account related information"
    )
]

# Create prompt
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful and polite bank support agent. Answer customer queries using the appropriate tool."),
    ("user", "{input}"),
])

# Create agent
agent = create_openai_tools_agent(llm, tools, prompt)

# Create agent executor
bank_support_agent = AgentExecutor(agent=agent, tools=tools, verbose=True)