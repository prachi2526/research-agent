# agents/writer.py
from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0.3)

def writer_node(state):
    print("--- Writer working ---")
    
    summary = state["summary"]
    query = state["query"]
    sources = state["sources"]
    
    # Extract just the URLs for citations
    urls = []
    for source in sources:
        lines = source.split("\n")
        for line in lines:
            if line.startswith("URL:"):
                urls.append(line.replace("URL:", "").strip())
    
    urls_text = "\n".join([f"- {url}" for url in urls])
    
    prompt = f"""
    You are a professional research writer. Using the research summary below,
    write a polished, well-structured report that answers this question:
    
    Question: {query}
    
    Research Summary:
    {summary}
    
    Format the report with:
    - A clear title
    - An executive summary (2-3 sentences)
    - Key findings with headers
    - A conclusion
    
    Be professional, concise, and insightful.
    """
    
    response = llm.invoke(prompt)
    
    # Append citations at the end
    final_report = response.content.strip()
    final_report += f"\n\n---\n**Sources**\n{urls_text}"
    
    print("Writer finished report")
    
    return {
        "report": final_report,
        "status": "complete"
    }