from app.graph.state import TravelState

def understand_request(state: TravelState) -> TravelState:
    
    user_request = state['user_request']
    
    print("\n==============================")
    print("UNDERSTAND REQUEST NODE")
    print("==============================")
    
    print(f"User request: {user_request}")
    
    return state