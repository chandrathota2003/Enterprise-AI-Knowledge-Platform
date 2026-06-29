from backend.services.router_service import (
    route_query
)


def router_node(
    state
):

    route = route_query(
        question=state["question"],
        history=state.get(
            "history",
            []
        )
    )

    print("\n===== ROUTE =====")
    print(route)

    state["route"] = route

    return state