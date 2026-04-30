import os
import zipfile

def create_and_zip_project():
    project_dir = "tiktok_agent_project"
    zip_filename = f"{project_dir}.zip"

    # 1. 创建项目文件夹
    os.makedirs(project_dir, exist_ok=True)

    # 2. 准备文件内容
    requirements_content = """crewai
langchain-openai
"""

    main_py_content = """from crewai import Agent, Task, Crew, Process
from langchain_openai import ChatOpenAI
import os

# 配置大模型 (请替换为您自己的 API KEY)
os.environ["OPENAI_API_KEY"] = "YOUR_API_KEY"
llm = ChatOpenAI(model="gpt-4-turbo", temperature=0.7)

# ==========================================
# 第一步：定义 Agent 团队 (角色设定)
# ==========================================

trend_analyst = Agent(
    role='资深 TikTok 北美市场数据分析师',
    goal='分析 TikTok 上关于【行车记录仪/车载智慧屏】的最新爆款视频，提取最有效的 Hook 结构和受众痛点。',
    backstory='你深谙北美车主的心理，对 TikTok 算法有极深的理解，能够敏锐捕捉到哪些开场白能在前 3 秒留住观众。',
    verbose=True,
    allow_delegation=False,
    llm=llm
)

script_writer = Agent(
    role='北美本土化短视频金牌编剧',
    goal='根据趋势分析，撰写具有极强转化率的英文口播脚本和分镜提示词。',
    backstory='你精通美式英语和流行梗。同时，你极其严谨，绝不虚构产品功能（例如：明确知晓行车记录仪无 SIM 卡功能，仅支持内存卡），并能在脚本中巧妙融合这些真实参数。',
    verbose=True,
    allow_delegation=False,
    llm=llm
)

visual_director = Agent(
    role='AI 视觉导演与分镜师',
    goal='将文字脚本转化为具体的 Midjourney 和 Veo 提示词，以生成赛博朋克风/工业风的产品 B-roll 素材。',
    backstory='你精通各种 AI 图像和视频生成工具的 Prompt 语法，擅长通过参数控制画面光影、运镜（如推轨、平移）和赛博朋克质感。',
    verbose=True,
    allow_delegation=False,
    llm=llm
)

compliance_reviewer = Agent(
    role='内容合规与质量总监',
    goal='审核最终整合的脚本和分镜描述，确保无语法错误、无参数幻觉、符合 TikTok 社区规范，并输出最终执行清单。',
    backstory='你是最后一道防线，拥有极其苛刻的眼光，确保输出的每一个字和每一个画面描述都能直接投入生产流水线。',
    verbose=True,
    allow_delegation=False,
    llm=llm
)

# ==========================================
# 第二步：定义工作任务 (长链推理流)
# ==========================================

task1 = Task(
    description='搜索并分析目前北美 TikTok 上关于“车载智能硬件”的前 5 个爆款视频，总结出 3 个高转化率的 Hook 句式和对应的用户痛点。',
    expected_output='包含 3 个爆款 Hook 分析及用户痛点总结的 Markdown 报告。',
    agent=trend_analyst
)

task2 = Task(
    description='基于分析师提供的 Hook，为一款【仅支持内存卡、无高速WiFi】的新款夜视行车记录仪撰写一个 30 秒的短视频英文脚本。必须包含开头 Hook、产品卖点展示、以及强有力的 Call to Action。',
    expected_output='30秒英文口播脚本，附带每一句口播对应的视觉分镜建议。',
    agent=script_writer
)

task3 = Task(
    description='提取脚本中的分镜建议，为每一个分镜撰写详细的 Midjourney 静态背景提示词（赛博朋克车库风格）和 Veo 动态视频生成提示词。',
    expected_output='结构化的 AI 绘画与视频生成 Prompt 清单。',
    agent=visual_director
)

task4 = Task(
    description='校验前序所有工作成果，检查脚本是否提到了不存在的 SIM/WiFi 功能，英语是否地道，视觉风格是否统一。输出最终版的《短视频制作全案》。',
    expected_output='最终可直接用于生产的《短视频制作全案》文档，包含脚本、分镜和 AI 提示词。',
    agent=compliance_reviewer
)

# ==========================================
# 第三步：组建 Crew 并启动自动化流水线
# ==========================================

tiktok_auto_crew = Crew(
    agents=[trend_analyst, script_writer, visual_director, compliance_reviewer],
    tasks=[task1, task2, task3, task4],
    process=Process.sequential
)

if __name__ == "__main__":
    print("🚀 启动 TikTok 汽车电子多 Agent 自动化流水线...")
    result = tiktok_auto_crew.kickoff()
    print("✅ 执行完毕！")
"""

    # 3. 将内容写入文件
    with open(os.path.join(project_dir, "requirements.txt"), "w", encoding="utf-8") as f:
        f.write(requirements_content)
        
    with open(os.path.join(project_dir, "main.py"), "w", encoding="utf-8") as f:
        f.write(main_py_content)

    print(f"✅ 项目文件已成功写入到目录: {project_dir}/")

    # 4. 打包成 zip
    with zipfile.ZipFile(zip_filename, 'w', zipfile.ZIP_DEFLATED) as zipf:
        for root, _, files in os.walk(project_dir):
            for file in files:
                file_path = os.path.join(root, file)
                # 保持相对路径结构
                arcname = os.path.relpath(file_path, os.path.dirname(project_dir))
                zipf.write(file_path, arcname)
                
    print(f"📦 压缩包已成功生成: {zip_filename}")

if __name__ == "__main__":
    create_and_zip_project()