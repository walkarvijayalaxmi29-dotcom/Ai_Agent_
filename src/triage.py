
from typing import TypedDict
from langgraph.graph import StateGraph, START, END


class Ticket(TypedDict):
    message: str
    category: str
    result: str


# Node 1: Classify the student ticket
def classify(state: Ticket):
    message = state["message"].lower()

    if "refund" in message or "money" in message:
        category = "refund"

    elif "fee" in message or "payment" in message:
        category = "fees"

    elif "course" in message:
        category = "course"

    else:
        category = "general"

    print("Ticket category:", category)

    return {"category": category}


# Node 2: Route the ticket to the right department
def route_ticket(state: Ticket):
    routes = {
        "refund": "Send to refund department",
        "fees": "Send to accounts & fees desk",
        "course": "Send to academic admissions team",
        "general": "Send to general student helpdesk",
    }

    return {"result": routes[state["category"]]}


# Build and compile the graph
builder = StateGraph(Ticket)

builder.add_node("classify", classify)
builder.add_node("route", route_ticket)

builder.add_edge(START, "classify")
builder.add_edge("classify", "route")
builder.add_edge("route", END)

graph = builder.compile()


# Execute the graph
if __name__ == "__main__":
    sample_ticket = {
        "message": "I want my money back",
        "category": "",
        "result": ""
    }
print(graph.invoke(sample_ticket))
