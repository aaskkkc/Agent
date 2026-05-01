"""
多智能体协同运营自动化系统 MVP
基于 CrewAI，包含 Researcher、Strategist、Writer、Publisher 四个 Agent
需要设置环境变量 OPENAI_API_KEY（推荐通过 .env 加载）
"""
import os
from dotenv import load_dotenv
from crewai import Agent, Task, Crew, Process
from langchain_openai import ChatOpenAI

# 加载 .env 文件中的环境变量
load_dotenv()

# 初始化 LLM
llm = ChatOpenAI(
    model="gpt-3.5-turbo",
    temperature=0.7,
    openai_api_key=os.getenv("OPENAI_API_KEY")
)

# -------------------- 定义 Agents --------------------
researcher = Agent(
    role="热点研究员",
    goal="从给定的数据源中发现当前最受关注的话题，并提炼出 3 个关键信息点",
    backstory="你是一位资深社交媒体分析师，擅长从噪音中识别信源。",
    llm=llm,
    verbose=True,
    allow_delegation=False
)

strategist = Agent(
    role="内容策略师",
    goal="根据研究员提供的信息，制定一条可执行的内容策略，包括目标人群、切入角度和情绪基调",
    backstory="你是一位获奖无数的内容策略专家，擅长将洞察转化为爆款方向。",
    llm=llm,
    verbose=True,
    allow_delegation=False
)

writer = Agent(
    role="文案写手",
    goal="依据策略师的方案，针对指定平台生成 3 条不同风格的原创文案，每条 50-100 字",
    backstory="你是一位全栈文案，能同时驾驭公众号、小红书和 Twitter 的文风。",
    llm=llm,
    verbose=True,
    allow_delegation=False
)

publisher = Agent(
    role="发布经理",
    goal="检查文案质量，为每条文案生成模拟的发布时间与平台，并按格式输出最终排期表",
    backstory="你是一位严谨的运营经理，对内容合规性和时效性有极高要求。",
    llm=llm,
    verbose=True,
    allow_delegation=False
)

# -------------------- 定义 Tasks --------------------
research_task = Task(
    description=(
        "当前日期：2026-05-01\n"
        "请从科技、AI、职场三大领域中选出今日最热的 3 个话题，"
        "为每个话题提取出最具传播力的信息点，并注明来源类型（如新闻、社媒热榜）。"
    ),
    expected_output="一份包含 3 个话题及其关键信息点的结构化报告，每条信息点附来源类型。",
    agent=researcher
)

strategy_task = Task(
    description=(
        "基于研究员提供的话题报告，选择其中一个话题，"
        "制定一条面向 25-35 岁互联网从业者的内容策略。"
        "需包含：切入角度、情绪基调（如共鸣、焦虑、希望）、建议的发布平台。"
    ),
    expected_output="一份 200 字以内的策略卡片，清晰列出角度、基调和平台。",
    agent=strategist
)

writing_task = Task(
    description=(
        "根据策略卡片，为选定的话题创作 3 条不同风格的文案：\n"
        "1. 微信公众号深度风格；2. 小红书种草风格；3. Twitter 短平快风格。\n"
        "每条 50-100 字，注意遵守平台调性。"
    ),
    expected_output="三条风格迥异的文案，每条前标注对应平台。",
    agent=writer
)

publish_task = Task(
    description=(
        "审查三条文案，为每条分配一个模拟发布时间（今天 24 小时内）和对应平台，"
        "以表格形式输出最终排期，格式包含：平台、发布时间、文案摘要、质量标记（OK/需修改）。"
    ),
    expected_output="一个清晰的排期表格，包含所有必要的字段。",
    agent=publisher
)

# -------------------- 组装 Crew --------------------
crew = Crew(
    agents=[researcher, strategist, writer, publisher],
    tasks=[research_task, strategy_task, writing_task, publish_task],
    process=Process.sequential,  # 长链推理顺序执行
    verbose=True
)

# -------------------- 启动协同 --------------------
if __name__ == "__main__":
    if not os.getenv("OPENAI_API_KEY"):
        raise ValueError("请在 .env 文件中设置 OPENAI_API_KEY")
    print("🚀 启动多 Agent 协同运营自动化...")
    result = crew.kickoff()
    print("\n======== 最终产出 ========")
    print(result)