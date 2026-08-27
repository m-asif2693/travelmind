from typing import TypedDict

class TravelState(TypedDict,total=False):
    user_request:str
    
    destination: str
    duration:int
    budget:float
    preferences: list[str]
    
    initial_plan:str
    validation_result: str
    
    final_response: str