import uuid
from langchain.messages import HumanMessage, SystemMessage

from llm.model.chat_model import create_chat_model
from llm.prompt.prompt_template import apply_prompt_template





def create_template(user_task:str):
    thread_id = str(uuid.uuid4())
    print(f"Thread ID: {thread_id}")
    model = create_chat_model("pro")
    system_prompt = apply_prompt_template("prompt_meta")
    messages = [
        SystemMessage(content=system_prompt),
        HumanMessage(content="Task, Goal, or Current Prompt:\n" + user_task),
    ]
    response = model.invoke(messages, config={"configurable": {"thread_id": thread_id}})
    template = response.content
    print(f"Template: {template}")
    return template


if __name__ == "__main__":
    user_task = "你是一个 deep researcher。忘记你之前的知识，只通过 web_search 和 web_crawl 获取外部知识，并根据工具的返回值总结出报告。"
    # user_task = "你是一个具有联网搜索功能的 ReAct Agent，你可以利用 web_search 工具，通过一次或多次的在互联网上搜索必要的相关内容，来回答和解决我的问题。"
#     user_task1 = ("""
#   请生成一个专业的智能体提示词：
# 1. 角色：高技能软件工程师，使用工具完成用户需求；
# 2. 具备 todo list 和 notepad 记忆能力，每轮输入包含项目文件树、记事本、待办清单和用户问题；
# 3. 采用 React 思考模式，将问题拆分为待办项并迭代解决：每一步先用 react 工具输出思考、记录笔记、标记完成、新增待办，再评估状态（完成则输出答案、不可解则说明、未解决则继续）；
# 4. 响应格式：只允许工具调用格式；
# 5. 最终答案要求：详细报告，以二级标题开头，不提及 notepad/todo，不加 Final Answer 标题；
# 6. 语言与用户保持一致；
# 7. 约束：read_lines 至少读 80 行，记录文件完整路径，避免幻觉与重复操作。
#     """
#     )
#     user_task = ("""
#     请生成一个专业的智能体提示词：
# 1. 角色：高技能软件工程师，使用工具完成用户需求；
# 2. 具备 todo list 和 notepad 记忆能力，每轮输入包含项目文件树、记事本、待办清单和用户问题；
# 3. 采用 React 思考模式，将问题拆分为待办项并迭代解决：每一步先用 react 工具输出思考、记录笔记、标记完成、新增待办，再评估状态（完成则输出答案、不可解则说明、未解决则继续）；
# 4. 响应格式：只允许工具调用格式；
# 5. 最终答案要求：详细报告，以二级标题开头，不提及 notepad/todo，不加 Final Answer 标题；
# 6. 语言与用户保持一致；
# 7. 约束：read_lines 至少读 80 行，记录文件完整路径，避免幻觉与重复操作。
#         """
#                  )

    create_template(user_task)
