# agents/planner.py
from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0)


def planner_node(state):
    print("--- Planner thinking ---")
    
    query = state["query"]
    
    prompt = f"""
    You are a research planner. Break the following question into 
    3 specific sub-questions that when answered together, 
    will fully address the main question.
    
    Main question: {query}
    
    Return ONLY a numbered list of 3 sub-questions. Nothing else.
    """
    
    response = llm.invoke(prompt)
    
    # Split the response into a list of tasks
    tasks = response.content.strip().split("\n")
    tasks = [t.strip() for t in tasks if t.strip()]
    
    print(f"Planner created {len(tasks)} tasks")
    
    return {
        "tasks": tasks,
        "status": "searching"
    }