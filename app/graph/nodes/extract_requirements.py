from pydantic import BaseModel,Field

from  app.graph.state import TravelState
from app.llm.gemini import get_llm

class TravelRequirements(BaseModel):
    destination:str = Field(
        description="The destination of the travel",
    )
    
    duration:int = Field(
        description="Number of days for the trip",   
    )
    
    budget:float = Field(
        description="The budget for the trip",
    )
    
    preferences:list[str] = Field(
        description="Travel preferences, such as activities, food, etc.",   
    )
    
    
def extract_requirements(state:TravelState):    
        user_request = state['user_request']
        
        llm = get_llm()
        
        structured_llm = llm.with_structured_output(TravelRequirements)  
        
        prompt = f"""
            You are a travel assistant. Extract the following information from the user's request: destination, duration, budget, and preferences.
            
            User request: {user_request}
            
            Extract the following information:

        - destination
        - duration in days
        - budget
        - preferences

        Return the information in the required structured format.
        """


        result = structured_llm.invoke(prompt)
        
        print("\n==============================")
        print("EXTRACT REQUIREMENTS NODE")
        print("==============================")

        print(f"Destination: {result.destination}")
        print(f"Duration: {result.duration}")
        print(f"Budget: {result.budget}")
        print(f"Preferences: {result.preferences}")
        
        
        return {
            "destination": result.destination,
            "duration": result.duration,
            "budget": result.budget,
            "preferences": result.preferences
        }