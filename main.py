# main.py
from langgraph.graph import StateGraph, END
from state import AgentState
from agents.planner import planner_node
from agents.searcher import searcher_node
from agents.analyst import analyst_node
from agents.writer import writer_node

def build_graph():
    # Create the graph with our shared state
    graph = StateGraph(AgentState)
    
    # Add each agent as a node
    graph.add_node("planner", planner_node)
    graph.add_node("searcher", searcher_node)
    graph.add_node("analyst", analyst_node)
    graph.add_node("writer", writer_node)
    
    # Define the flow — fixed edges, one after another
    graph.set_entry_point("planner")
    graph.add_edge("planner", "searcher")
    graph.add_edge("searcher", "analyst")
    graph.add_edge("analyst", "writer")
    graph.add_edge("writer", END)
    
    return graph.compile()


if __name__ == "__main__":
    # Build the graph
    app = build_graph()
    
    # Initial state — only query is filled, everything else empty
    initial_state = {
        "query": "What are the risks in the Indian EV market?",
        "tasks": [],
        "sources": [],
        "summary": "",
        "report": "",
        "status": "planning"
    }
    
    print("=== Research Agent Starting ===\n")
    
    # Run the full pipeline
    result = app.invoke(initial_state)
    
    print("\n=== FINAL REPORT ===\n")
    print(result["report"])