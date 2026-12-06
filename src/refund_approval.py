from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import interrupt, Command


class Refund(TypedDict):
    student: str
    amount: int
    approved: bool
    result: str


def prepare_refund(state: Refund):
    print(
        f"Prepare refund of ₹{state['amount']} "
        f"for {state['student']}"
    )

    return {"result": "Waiting for human approval"}


def approval_gate(state: Refund):

    decision = interrupt({
        "message": "Approve this refund?",
        "student": state["student"],
        "amount": state["amount"],
    })

    return {"approved": decision}


def process_refund(state: Refund):

    if state["approved"] is True:
        print("MOCK REFUND API CALLED")
        return {"result": "Refund approved and simulated"}

    else:
        return {"result": "Refund rejected"}


# Build graph
builder = StateGraph(Refund)

builder.add_node("prepare", prepare_refund)
builder.add_node("approval", approval_gate)
builder.add_node("process", process_refund)

builder.add_edge(START, "prepare")
builder.add_edge("prepare", "approval")
builder.add_edge("approval", "process")
builder.add_edge("process", END)

# Compile with memory checkpointer
graph = builder.compile(
    checkpointer=InMemorySaver()
)

# Configuration
config = {
    "configurable": {
        "thread_id": "student-001"
    }
}

# Initial request
request = {
    "student": "Rahul",
    "amount": 2000,
    "approved": False,
    "result": ""
}

# First execution
result = graph.invoke(request, config=config)

print("Paused:", result["__interrupt__"])

# Human approval
decision = input(
    "Enter approve or reject: "
).strip().lower()

# Resume execution
result = graph.invoke(
    Command(resume=(decision == "approve")),
    config=config
)

print("Final result:", result)