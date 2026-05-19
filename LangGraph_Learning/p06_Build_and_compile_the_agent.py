
from langgraph.graph import StateGraph, START, END

# 导入各模块：状态定义、LLM节点、工具节点、结束逻辑
from LangGraph_Learning.p02_define_state import MessagesState
from LangGraph_Learning.p03_define_model_node import llm_call
from LangGraph_Learning.p04_define_tool_node import tool_node
from LangGraph_Learning.p05_define_end_logic import should_continue


# 用 MessagesState 作为状态类型，创建状态图构建器
agent_builder = StateGraph(MessagesState)

# 添加节点：LLM调用节点 和 工具执行节点
agent_builder.add_node("llm_call", llm_call)
agent_builder.add_node("tool_node", tool_node)

# 添加边，定义节点之间的流转关系
agent_builder.add_edge(START, "llm_call")  # 入口 → LLM节点
agent_builder.add_conditional_edges(
    source="llm_call",              # 从 llm_call 节点出发
    path=should_continue,           # 由该函数决定走哪条路
    path_map=["tool_node", END]     # 可选路径：继续调用工具 或 结束
)
agent_builder.add_edge("tool_node", "llm_call")  # 工具执行完毕后返回LLM节点

# 编译状态图，生成可执行的 agent
agent = agent_builder.compile()

# 可视化 agent 的图结构（在 Jupyter Notebook 中使用）
from IPython.display import Image, display
display(Image(agent.get_graph(xray=True).draw_mermaid_png()))

# 调用 agent，传入用户消息
from langchain.messages import HumanMessage
messages = [HumanMessage(content="Add 3 and 4.")]
messages = agent.invoke({"messages": messages})

# 打印所有消息（包括中间步骤）
for m in messages["messages"]:
    m.pretty_print()

