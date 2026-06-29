from langgraph.graph import (
    StateGraph,
    END
)

from backend.agents.state import (
    AgentState
)

from backend.agents.router_node import (
    router_node
)

from backend.agents.rag_node import (
    rag_node
)

from backend.agents.compare_node import (
    compare_node
)

from backend.agents.insights_node import (
    insights_node
)

from backend.agents.analytics_node import (
    analytics_node
)

from backend.agents.cross_document_node import (
    cross_document_node
)


# ==========================================
# ROUTING FUNCTION
# ==========================================

def route_decision(
    state: AgentState
):

    route = state["route"]

    if route == "RAG":
        return "rag"

    elif route == "COMPARE":
        return "compare"

    elif route == "INSIGHTS":
        return "insights"

    elif route == "ANALYTICS":
        return "analytics"
    
    elif route == "CROSS_DOCUMENT":
        return "cross_document"

    return END


# ==========================================
# BUILD GRAPH
# ==========================================

builder = StateGraph(
    AgentState
)

# Nodes

builder.add_node(
    "router",
    router_node
)

builder.add_node(
    "rag",
    rag_node
)

builder.add_node(
    "compare",
    compare_node
)

builder.add_node(
    "insights",
    insights_node
)

builder.add_node(
    "analytics",
    analytics_node
)

builder.add_node(
    "cross_document",
    cross_document_node
)

# Entry

builder.set_entry_point(
    "router"
)

# Conditional Routing

builder.add_conditional_edges(
    "router",
    route_decision,
    {
        "rag": "rag",
        "compare": "compare",
        "insights": "insights",
        "analytics": "analytics",
        "cross_document": "cross_document"
    }
)

# End Nodes

builder.add_edge(
    "rag",
    END
)

builder.add_edge(
    "compare",
    END
)

builder.add_edge(
    "insights",
    END
)

builder.add_edge(
    "analytics",
    END
)

builder.add_edge(
    "cross_document",
    END
)

# Compile

agent_graph = builder.compile()
