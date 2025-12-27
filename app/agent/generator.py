from langchain_community.llms import Ollama
from agent.knowledge import load_knowledge

llm = Ollama(model="llama3")

def generate_dockerfile(info):
    knowledge = load_knowledge()
    prompt = f"""
You are a senior DevOps engineer.

MANDATORY RULES:
{knowledge}

Optimization Hints:
{info}

Generate a production-ready Dockerfile.
Return ONLY the Dockerfile.
"""
    return llm.invoke(prompt)