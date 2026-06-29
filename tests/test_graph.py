from backend.agents.graph import (
    agent_graph
)

result = agent_graph.invoke(
   {
  "question":
  "Compare leavePolicy.pdf and travelPolicy.pdf"
   }
)

print(result)