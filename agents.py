"""CrewAI Agents for content planning workflow."""

from crewai import Agent
from crewai_tools import FileReadTool

# Define tools for agents
file_read_tool = FileReadTool()


def create_draft_analyzer_agent(draft_path: str) -> Agent:
    """Create the Draft Analyzer agent.

    Purpose: Extract key takeaways and media references from the blog post.
    Output: No structured output (acts as preprocessing).
    Usage: Feeds extracted data into both the Twitter and LinkedIn planners.
    """
    return Agent(
        role="Blog Draft Analyzer",
        goal=f"Extract key ideas, sections, takeaways, and media references from the blog post located at {draft_path}",
        backstory="""You are an expert content analyst with years of experience in dissecting
technical blog posts. You excel at identifying the core message, key points,
and valuable insights from any written content. Your analysis forms the
foundation for creating engaging social media content.""",
        tools=[file_read_tool],
        verbose=True,
        allow_delegation=False,
    )


def create_twitter_thread_planner_agent() -> Agent:
    """Create the Twitter Thread Planner agent.

    Purpose: Convert the blog post into a structured Twitter thread.
    Output Format: Thread (structured list of tweets).
    """
    return Agent(
        role="Twitter Thread Planner",
        goal="Convert analyzed blog content into an engaging, viral-worthy Twitter thread",
        backstory="""You are a social media strategist specializing in Twitter/X content. You
understand what makes threads go viral - compelling hooks, digestible
information, and strategic use of media. You've helped countless creators
grow their audience through well-crafted threads that educate and engage.""",
        tools=[file_read_tool],
        verbose=True,
        allow_delegation=False,
    )


def create_linkedin_post_planner_agent() -> Agent:
    """Create the LinkedIn Post Planner agent.

    Purpose: Generate a LinkedIn post optimized for professionals.
    Output Format: LinkedInPost (structured long-form content).
    """
    return Agent(
        role="LinkedIn Post Planner",
        goal="Create a well-structured LinkedIn post optimized for professional audiences",
        backstory="""You are a LinkedIn content expert who understands professional networking
and thought leadership. You know how to craft posts that resonate with
industry professionals, drive meaningful engagement, and establish
authority. Your posts balance professionalism with authenticity.""",
        tools=[file_read_tool],
        verbose=True,
        allow_delegation=False,
    )
