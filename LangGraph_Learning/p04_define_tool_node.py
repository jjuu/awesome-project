from langchain.messages import ToolMessage


def tool_node(state: dict):
    """Performs the tool call"""
    from .p01_define_tools_and_model import tools_by_name

    result = []
    for tool_call in state["messages"][-1].tool_calls:
        tool = tools_by_name[tool_call["name"]]
        observation = tool.invoke(tool_call["args"])
        result.append(ToolMessage(content=observation, tool_call_id=tool_call["id"]))
    return {"messages": result}
