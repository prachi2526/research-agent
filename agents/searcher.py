# agents/searcher.py
from tavily import TavilyClient
from dotenv import load_dotenv
import os

load_dotenv()

client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

def searcher_node(state):
    print("--- Searcher working ---")
    
    tasks = state["tasks"]
    all_sources = []
    
    for task in tasks:
        print(f"Searching: {task}")
        
        response = client.search(
            query=task,
            max_results=2
        )
        
        for result in response["results"]:
            source = f"URL: {result['url']}\nCONTENT: {result['content']}"
            all_sources.append(source)
    
    print(f"Searcher found {len(all_sources)} sources")
    
    return {
        "sources": all_sources,
        "status": "analysing"
    }