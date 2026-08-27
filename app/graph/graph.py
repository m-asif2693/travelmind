from langgraph.graph import StateGraph, START,END
from app.graph.state import TravelState
from app.graph.nodes.understand_request import (understand_request)
from app.graph.nodes.extract_requirements import (extract_requirements)

def build_graph():
    builder = StateGraph(TravelState)
    
    # Add node 
    builder.add_node("understand_request", understand_request)
    builder.add_node("extract_requirements", extract_requirements)
    
    
    builder.add_edge(START, "understand_request")
    builder.add_edge("understand_request", "extract_requirements")
    builder.add_edge("extract_requirements", END)
    
    return builder.compile()

travel_graph = build_graph()