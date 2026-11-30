
import os
from datetime import date

from dotenv import load_dotenv
from crewai import Agent, Task, Crew, Process
from crewai_tools import SerperDevTool

# ==========================================
# 1. LOAD ENVIRONMENT VARIABLES
# ==========================================

load_dotenv(override=True)

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
SERPER_API_KEY = os.getenv("SERPER_API_KEY")

if not OPENAI_API_KEY:
    raise ValueError("OPENAI_API_KEY is missing in .env")

if not SERPER_API_KEY:
    raise ValueError("SERPER_API_KEY is missing in .env")

os.environ["OPENAI_API_KEY"] = OPENAI_API_KEY

today = date.today().strftime("%B %d, %Y")

print(f"\nStarting Tech Newsletter Crew for {today}\n")

# ==========================================
# 2. INITIALIZE SEARCH TOOL
# ==========================================

search = SerperDevTool()

# ==========================================
# 3. CREATE RESEARCHER AGENT
# ==========================================

researcher = Agent(
    role="Technology News Researcher",

    goal=(
        f"Find today's top 3 important technology news stories "
        f"for {today}. Provide accurate and recent information."
    ),

    backstory=(
        "You are an experienced technology news researcher. "
        "You specialize in identifying important developments "
        "in artificial intelligence, software, cybersecurity, "
        "technology companies, gadgets and innovation. "
        "You use web search to verify news, headlines, dates "
        "and original source URLs. You prioritize reliable "
        "and current information."
    ),

    tools=[search],

    llm=f"openai/{OPENAI_MODEL}",

    verbose=True
)

# ==========================================
# 4. CREATE WRITER AGENT
# ==========================================

writer = Agent(
    role="Technology Newsletter Writer",

    goal=(
        "Transform the researcher's findings into a concise, "
        "interesting and easy-to-read technology newsletter."
    ),

    backstory=(
        "You are a professional technology newsletter writer. "
        "You convert complex technology developments into "
        "simple and engaging updates. You receive research "
        "from the Researcher and use only that information. "
        "You do not have web search tools and must never "
        "invent news or additional facts."
    ),

    llm=f"openai/{OPENAI_MODEL}",

    verbose=True
)

# ==========================================
# 5. CREATE RESEARCH TASK
# ==========================================

find = Task(
    description=(
        f"Research today's top 3 technology news stories "
        f"for {today}.\n\n"
        "Use your SerperDevTool to search the web.\n"
        "Find exactly 3 significant and genuinely recent "
        "technology news stories.\n\n"
        "For each story provide:\n"
        "1. News headline.\n"
        "2. A brief explanation of what happened.\n"
        "3. Why the story is important.\n"
        "4. Original source name and URL.\n"
        "5. Publication date, if available.\n\n"
        "Prioritize reliable news sources and verify that "
        "the stories are relevant to today's date. "
        "Do not present old news as today's news."
    ),

    expected_output=(
        "Research report containing exactly 3 verified "
        "technology news stories, each with a headline, "
        "short explanation, importance, source URL and "
        "publication date where available."
    ),

    agent=researcher
)

# ==========================================
# 6. CREATE NEWSLETTER WRITING TASK
# ==========================================

write = Task(
    description=(
        "Use the researcher's output provided in your task "
        "context to create a technology newsletter.\n\n"
        "Write exactly 5 lines using this format:\n\n"
        "Tech in 5 lines\n"
        "1. First technology news story.\n"
        "2. Second technology news story.\n"
        "3. Third technology news story.\n"
        "Why it matters: One-line overall conclusion.\n\n"
        "Keep each news story concise and informative. "
        "Use only the researcher's findings. "
        "Do not perform web searches or invent information."
    ),

    expected_output=(
        "A technology newsletter containing EXACTLY 5 lines. "
        "Line 1 must be 'Tech in 5 lines'. "
        "Lines 2, 3 and 4 must contain the three numbered "
        "technology news stories. "
        "Line 5 must start with 'Why it matters:'. "
        "Do not add introductions, conclusions, explanations "
        "or any additional lines."
    ),

    agent=writer,

    context=[find]
)

# ==========================================
# 7. CREATE CREW
# ==========================================

crew = Crew(
    agents=[researcher, writer],

    tasks=[find, write],

    process=Process.sequential,

    verbose=True
)

# ==========================================
# 8. EXECUTE CREW
# ==========================================

print("\nResearcher is searching for today's tech news...\n")

result = crew.kickoff()

print("\n" + "=" * 50)
print("FINAL TECH NEWSLETTER")
print("=" * 50)

print(result)

print("=" * 50)
