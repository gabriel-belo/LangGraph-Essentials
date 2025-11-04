from IPython.display import Image, display
import operator
from typing import Annotated, List, Literal, TypedDict
from langgraph.graph import END, START, StateGraph
from langgraph.types import Command, interrupt

class State(TypedDict):
    nlist: Annotated[List[str], operator.add]

def a(state:State):
    return {"nlist":["A"]}

def b(state:State):
    return {"nlist":["B"]}

def c(state:State):
    return {"nlist":["C"]}

def bb(state:State):
    return {"nlist":["BB"]}

def cc(state:State):
    return {"nlist":["CC"]}

def d(state:State):
    return {"nlist":["D"]}

builder= StateGraph(State)

builder.add_node("a", a)
builder.add_node("b", b)
builder.add_node("c", c)
builder.add_node("bb", bb)
builder.add_node("cc", cc)
builder.add_node("d", d)

builder.add_edge(START, "a")
builder.add_edge("a", "b")
builder.add_edge("a", "c")
builder.add_edge("b", "bb")
builder.add_edge("c", "cc")
builder.add_edge("bb", "d")
builder.add_edge("cc", "d")

graph= builder.compile()
display(Image(graph.get_graph().draw_mermaid_png()))