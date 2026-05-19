# state.py
from typing import TypedDict, List

class AgentState(TypedDict):
    query: str           # the user's original question
    tasks: List[str]     # sub-questions the Planner creates
    sources: List[str]   # raw search results the Searcher finds
    summary: str         # the Analyst's synthesized findings
    report: str          # the Writer's final output
    status: str          # tracks where we are: "planning", "searching", etc.