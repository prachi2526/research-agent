# agents/analyst.py
from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0)

def analyst_node(state):
    print("--- Analyst working ---")
    
    sources = state["sources"]
    query = state["query"]
    
    # Join all sources into one big text block
    sources_text = "\n\n".join(sources)
    
    prompt = f"""
    You are a research analyst. Based on the sources below, 
    synthesize the key findings that answer this question:
    
    Question: {query}
    
    Sources:
    {sources_text}
    
    Write a clear, structured summary of the most important findings.
    Group related points together. Be concise but comprehensive.
    """
    
    response = llm.invoke(prompt)
    
    print("Analyst finished synthesizing")
    
    return {
        "summary": response.content.strip(),
        "status": "writing"
    }