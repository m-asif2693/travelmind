from app.graph.graph import travel_graph

result = travel_graph.invoke(
    {
    "user_request":  "I want to visit Dubai for 5 days "
            "with a budget of $1500. "
            "I like beaches and sightseeing."
    }
)

print("\n==============================")
print("FINAL RESULT")
print("==============================")

print(result)