# main.py - FIXED VERSION
import warnings
warnings.filterwarnings('ignore')
import os
from dotenv import load_dotenv
load_dotenv()

# ===== Keys & Model =====
os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY", "")
os.environ["OPENAI_MODEL_NAME"] = os.getenv("OPENAI_MODEL_NAME", "gpt-3.5-turbo")
os.environ["SERPER_API_KEY"] = os.getenv("SERPER_API_KEY", "")

print("🚀 Starting Job Application AI System...")

# Initialize the tools
from crewai import Agent, Crew, Task
from crewai_tools import (
    FileReadTool,
    MDXSearchTool,
    SerperDevTool
)

# ✅ FIXED: Import corrected custom tool
try:
    from custom_tools_selenium import read_website_content
    print("✅ Custom Selenium tool imported successfully")
except ImportError as e:
    print(f"❌ Failed to import custom tool: {e}")
    exit(1)

# Initialize other tools
search_tool = SerperDevTool()
read_resume = FileReadTool(file_path='./fake_resume.md')
semantic_search_resume = MDXSearchTool(mdx='./fake_resume.md')

print("✅ All tools initialized")

# ✅ SIMPLIFIED TOOL INSTRUCTIONS (CrewAI tự handle format)
TOOL_USE_INSTRUCTIONS = """
Khi sử dụng tools:
1. Để đọc website: sử dụng Read website content tool với URL
2. Để tìm kiếm: sử dụng Search the internet with Serper tool
3. Để đọc resume: sử dụng File Read Tool hoặc MDX Search Tool
4. Luôn kiểm tra kết quả tool trước khi tiếp tục
"""

# ===== AGENTS =====
print("🤖 Creating AI Agents...")

# Agent 1: Researcher
researcher = Agent(
    role="Tech Job Researcher",
    goal="Phân tích job posting chi tiết để giúp ứng viên hiểu rõ yêu cầu công việc",
    tools=[read_website_content, search_tool],
    verbose=True,
    backstory=(
        "Bạn là chuyên gia phân tích job posting với khả năng trích xuất thông tin "
        "quan trọng từ trang tuyển dụng. Bạn giúp xác định chính xác các kỹ năng, "
        "kinh nghiệm và yêu cầu mà nhà tuyển dụng đang tìm kiếm."
    )
)

# Agent 2: Profiler
profiler = Agent(
    role="Personal Profiler for Engineers",
    goal="Nghiên cứu sâu về profile ứng viên để tạo ra bức tranh toàn diện về năng lực",
    tools=[read_website_content, search_tool, read_resume, semantic_search_resume],
    verbose=True,
    backstory=(
        "Bạn là chuyên gia phân tích profile cá nhân với khả năng tổng hợp thông tin "
        "từ nhiều nguồn khác nhau (GitHub, resume, personal writeup) để tạo ra "
        "profile chuyên nghiệp và toàn diện của ứng viên."
    )
)

# Agent 3: Resume Strategist
resume_strategist = Agent(
    role="Resume Strategist for Engineers",
    goal="Tối ưu hóa resume để phù hợp hoàn hảo với job requirements",
    tools=[read_website_content, search_tool, read_resume, semantic_search_resume],
    verbose=True,
    backstory=(
        "Bạn là chiến lược gia resume với khả năng điều chỉnh và tối ưu hóa resume "
        "để highlight những kỹ năng và kinh nghiệm phù hợp nhất với công việc. "
        "Bạn đảm bảo resume luôn chân thực nhưng được present một cách tối ưu nhất."
    )
)

# Agent 4: Interview Preparer
interview_preparer = Agent(
    role="Engineering Interview Preparer",
    goal="Chuẩn bị câu hỏi phỏng vấn và talking points dựa trên resume và job requirements",
    tools=[read_website_content, search_tool, read_resume, semantic_search_resume],
    verbose=True,
    backstory=(
        "Bạn là chuyên gia chuẩn bị phỏng vấn với khả năng dự đoán các câu hỏi "
        "và tình huống phỏng vấn. Bạn giúp ứng viên chuẩn bị kỹ lưỡng để tự tin "
        "trả lời mọi câu hỏi và thể hiện tốt nhất bản thân."
    )
)

print("✅ All agents created successfully")

# ===== TASKS =====
print("📋 Creating Tasks...")

# Task 1: Research Job Requirements
research_task = Task(
    description=(
        "Phân tích job posting từ URL: {job_posting_url}\n\n"
        "Nhiệm vụ:\n"
        "1. Sử dụng Read website content tool để đọc nội dung job posting\n"
        "2. Trích xuất và phân tích:\n"
        "   - Yêu cầu kỹ năng (technical & soft skills)\n"
        "   - Kinh nghiệm cần thiết\n"
        "   - Trách nhiệm công việc chính\n"
        "   - Qualification requirements\n"
        "   - Company culture & values\n"
        "3. Tổ chức thông tin dưới dạng structured format\n"
        "4. Highlight những keywords quan trọng cho ATS"
    ),
    expected_output=(
        "Báo cáo phân tích job requirements bao gồm:\n"
        "- Danh sách kỹ năng required/preferred\n"
        "- Kinh nghiệm cần thiết\n"
        "- Trách nhiệm công việc chính\n"
        "- Keywords quan trọng cho ATS\n"
        "- Insights về company culture"
    ),
    agent=researcher,
    async_execution=False
)

# Task 2: Profile Analysis
profile_task = Task(
    description=(
        "Phân tích comprehensive profile của ứng viên từ:\n"
        "- GitHub: {github_url}\n"
        "- Personal writeup: {personal_writeup}\n"
        "- Existing resume\n\n"
        "Nhiệm vụ:\n"
        "1. Thu thập thông tin từ GitHub (projects, contributions, skills)\n"
        "2. Phân tích personal writeup để hiểu background\n"
        "3. Review existing resume để hiểu experience\n"
        "4. Tạo comprehensive profile document\n"
        "5. Identify strengths và unique selling points"
    ),
    expected_output=(
        "Comprehensive profile document bao gồm:\n"
        "- Technical skills và proficiency levels\n"
        "- Project experiences và achievements\n"
        "- Professional background\n"
        "- Unique strengths và selling points\n"
        "- Areas for emphasis trong job application"
    ),
    agent=profiler,
    async_execution=False
)

# Task 3: Resume Optimization
resume_strategy_task = Task(
    description=(
        "Tối ưu hóa resume dựa trên job requirements và candidate profile.\n\n"
        "Nhiệm vụ:\n"
        "1. So sánh current resume với job requirements\n"
        "2. Identify gaps và opportunities\n"
        "3. Restructure resume để highlight relevant experience\n"
        "4. Optimize keywords cho ATS\n"
        "5. Enhance descriptions để show impact\n"
        "6. Ensure consistent formatting\n\n"
        "QUAN TRỌNG: Không được bịa đặt thông tin, chỉ optimize cách present"
    ),
    expected_output=(
        "Optimized resume trong markdown format với:\n"
        "- Updated summary section\n"
        "- Restructured experience section\n"
        "- Enhanced skills section\n"
        "- Optimized keywords cho ATS\n"
        "- Professional formatting"
    ),
    output_file="tailored_resume.md",
    context=[research_task, profile_task],
    agent=resume_strategist
)

# Task 4: Interview Preparation
interview_preparation_task = Task(
    description=(
        "Chuẩn bị comprehensive interview materials dựa trên tailored resume và job requirements.\n\n"
        "Nhiệm vụ:\n"
        "1. Tạo likely interview questions (technical + behavioral)\n"
        "2. Chuẩn bị talking points cho từng section của resume\n"
        "3. Prepare STAR method examples\n"
        "4. Anticipate challenge questions\n"
        "5. Create questions to ask interviewer\n"
        "6. Prepare elevator pitch"
    ),
    expected_output=(
        "Complete interview preparation guide bao gồm:\n"
        "- Predicted interview questions với suggested answers\n"
        "- Key talking points cho resume highlights\n"
        "- STAR method examples\n"
        "- Questions to ask interviewer\n"
        "- 30-second elevator pitch\n"
        "- Tips for addressing potential weaknesses"
    ),
    output_file="interview_materials.md",
    context=[research_task, profile_task, resume_strategy_task],
    agent=interview_preparer
)

print("✅ All tasks created successfully")

# ===== CREW SETUP =====
print("👥 Setting up Crew...")

job_application_crew = Crew(
    agents=[researcher, profiler, resume_strategist, interview_preparer],
    tasks=[research_task, profile_task, resume_strategy_task, interview_preparation_task],
    verbose=True
)

print("✅ Crew assembled successfully")

# ===== EXECUTION =====
print("🎯 Starting execution...")

job_application_inputs = {
    'job_posting_url': 'https://www.topcv.vn/viec-lam/technical-lead-ai-data-science-data-engineering/1834082.html?ta_source=JobSearchList_LinkDetail&u_sr_id=J9cSeRCEzKq52DRl5n8eiQcbbIsvjG07oLYEUrgL_1755656287',
    'github_url': 'https://github.com/joaomdmoura',
    'personal_writeup': """Noah is an accomplished Software Engineering Leader with 18 years of experience, 
    specializing in managing remote and in-office teams, and expert in multiple programming languages and frameworks. 
    He holds an MBA and a strong background in AI and data science. Noah has successfully led major tech initiatives 
    and startups, proving his ability to drive innovation and growth in the tech industry. 
    Ideal for leadership roles that require a strategic and innovative approach."""
}

try:
    print("🚀 Executing job application workflow...")
    result = job_application_crew.kickoff(inputs=job_application_inputs)
    
    print("\n" + "="*60)
    print("🎉 EXECUTION COMPLETED SUCCESSFULLY!")
    print("="*60)
    print(f"\n📄 Result Summary:\n{result}")
    
    # Display outputs if available
    if os.path.exists("tailored_resume.md"):
        print("\n✅ tailored_resume.md created successfully")
    
    if os.path.exists("interview_materials.md"):
        print("✅ interview_materials.md created successfully")
        
except Exception as e:
    print(f"\n❌ Execution failed: {e}")
    import traceback
    traceback.print_exc()

print("\n🎯 Job Application AI System completed!")