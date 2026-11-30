# Tech Newsletter CrewAI – Two-Agent Workflow

A simple multi-agent AI project built with **CrewAI** that researches current technology news and turns the findings into a concise five-line newsletter.

## Project Overview

This project uses two AI agents working sequentially:

1. **Technology News Researcher** – searches the web for exactly three recent technology news stories using `SerperDevTool`.
2. **Technology Newsletter Writer** – uses the researcher's findings to create a short newsletter containing exactly five lines.

The researcher gathers the information first. The writer then receives that research as task context, so it can prepare the newsletter without performing another web search.

## Workflow

```text
Start
  |
  v
Load API keys from .env
  |
  v
Researcher Agent
  |
  |-- Search the web using SerperDevTool
  |-- Identify 3 recent technology stories
  |-- Capture headlines, summaries, importance and sources
  |
  v
Writer Agent
  |
  |-- Receives Researcher output through task context
  |-- Creates an exactly 5-line newsletter
  |
  v
Print Final Tech Newsletter
```

## Technologies Used

- **Python** – project language
- **CrewAI** – multi-agent orchestration framework
- **CrewAI Tools** – provides the Serper search tool
- **SerperDevTool** – web search for current technology news
- **OpenAI** – language model used by both agents
- **python-dotenv** – loads API keys and configuration from `.env`

## Project Structure

```text
Two-Agent Tech Newsletter/
│
├── news_crew.py       # Main CrewAI application
├── .env               # API keys and model configuration (keep private)
├── .gitignore         # Prevents secret files and virtual environments from being committed
└── README.md          # Project documentation
```

## Setup

### 1. Create and activate a virtual environment

This project was run using Python 3.12.

```cmd
py -3.12 -m venv venv312
venv312\Scripts\activate
```

### 2. Install the dependencies

```cmd
python -m pip install --upgrade pip
pip install crewai crewai-tools python-dotenv
```

### 3. Configure environment variables

Create a file named `.env` in the project folder:

```dotenv
OPENAI_API_KEY=your_openai_api_key
OPENAI_MODEL=gpt-4o-mini
SERPER_API_KEY=your_serper_api_key
```

Replace the placeholder values with your own API keys.

**Security:** Never share your `.env` file or commit it to GitHub. Do not paste API keys into source code or public posts.

### 4. Run the project

Make sure the virtual environment is activated, then run:

```cmd
python news_crew.py
```

The Researcher agent searches for current technology news. After the research task completes, the Writer agent produces the final newsletter in the terminal.

## Agent and Task Design

| Component | Responsibility |
|---|---|
| Researcher Agent | Finds and verifies three recent technology news stories |
| Research Task | Collects each headline, explanation, importance, source URL and publication date where available |
| Writer Agent | Converts the research into a concise newsletter |
| Writing Task | Produces exactly five lines using the Researcher task output as context |
| Crew | Runs both agents using sequential processing |

### Sequential task execution

The crew uses:

```python
process=Process.sequential
```

The Writer task receives the Researcher's output through:

```python
context=[find]
```

This task context connection is important: it allows the second agent to work from the first agent's research instead of starting independently.

## Expected Newsletter Format

The final output follows this five-line structure:

```text
Tech in 5 lines
1. First technology news story.
2. Second technology news story.
3. Third technology news story.
Why it matters: One-line overall conclusion.
```

The actual news stories change depending on the latest information found when the script runs.

## Key Learnings

- Understood how to create and configure multiple AI agents with CrewAI.
- Learned how to assign each agent a clear role, goal and backstory.
- Integrated a web-search tool so an agent can research current information.
- Connected sequential tasks using task context.
- Learned how to separate research and writing responsibilities.
- Used environment variables to keep API credentials outside the Python source code.
- Ran and tested a complete multi-agent workflow from the Windows Command Prompt.

## Troubleshooting

### OpenAI API key error

- Confirm that `.env` is in the same folder as `news_crew.py`.
- Check that the variable is named `OPENAI_API_KEY`.
- Ensure the key is valid and has not been revoked.
- The script uses `load_dotenv(override=True)` so values in the project `.env` file take precedence over older environment variables already set in Windows.

### Serper API key error

- Confirm that `.env` contains `SERPER_API_KEY`.
- Check that the Serper API key is valid.

### Missing package error

Activate the virtual environment and install the dependencies again:

```cmd
venv312\Scripts\activate
pip install crewai crewai-tools python-dotenv
```

## Future Improvements

- Add categories such as AI, cybersecurity, gadgets and software.
- Include a configurable number of news stories.
- Export the newsletter to Markdown, email or a daily report.
- Add source validation and duplicate-news checks.
- Schedule the workflow to run automatically each day.

---

**Assignment:** Week 4 – Day 4: Two-Agent Crew for a Tech Newsletter  
**Project file:** `news_crew.py`