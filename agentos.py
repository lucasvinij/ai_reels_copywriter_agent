from agno.agent import Agent
from agno.models.google import Gemini
from agno.tools.tavily import TavilyTools
from agno.os import AgentOS
from agno.db.sqlite import SqliteDb
from dotenv import load_dotenv
import uvicorn
from reels_tools import list_creators, get_creator_transcripts

load_dotenv()

db = SqliteDb(db_file="tmp/ agno.db")

copywriter = Agent(
    model=Gemini(id="gemini-2.0-flash-001"),
    name="copywriter",

    add_history_to_context=True,
    num_history_runs=10,
    db=db,

    tools=[TavilyTools(), list_creators, get_creator_transcripts],

    debug_mode=True, 
    
    instructions=open("prompts/copywriter.md").read()

    
)


agent_os = AgentOS(agents=[copywriter])
app = agent_os.get_app()

if __name__ == "__main__":
    agent_os.serve("agentos:app", reload=True)