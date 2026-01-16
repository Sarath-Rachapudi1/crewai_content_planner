"""CrewAI Crews for Twitter and LinkedIn content planning."""

from crewai import Crew, Process

from agents import (
    create_draft_analyzer_agent,
    create_twitter_thread_planner_agent,
    create_linkedin_post_planner_agent,
)
from tasks import (
    create_analyze_draft_task,
    create_twitter_thread_task,
    create_linkedin_post_task,
)


def create_twitter_planning_crew(
    draft_path: str,
    path_to_example_threads: str = "reference_content/example_threads.md",
) -> Crew:
    """Create the Twitter Planning Crew.

    This crew:
    1. Analyzes the blog draft (Draft Analyzer)
    2. Generates a structured Twitter thread (Twitter Thread Planner)
    """
    # Create agents
    draft_analyzer = create_draft_analyzer_agent(draft_path)
    twitter_planner = create_twitter_thread_planner_agent()

    # Create tasks
    analyze_task = create_analyze_draft_task(draft_analyzer, draft_path)
    twitter_task = create_twitter_thread_task(
        twitter_planner,
        path_to_example_threads,
        context=[analyze_task],
    )

    return Crew(
        agents=[draft_analyzer, twitter_planner],
        tasks=[analyze_task, twitter_task],
        process=Process.sequential,
        verbose=True,
    )


def create_linkedin_planning_crew(
    draft_path: str,
    path_to_example_linkedin: str = "reference_content/example_linkedin.md",
) -> Crew:
    """Create the LinkedIn Planning Crew.

    This crew:
    1. Analyzes the blog draft (Draft Analyzer)
    2. Generates a structured LinkedIn post (LinkedIn Post Planner)
    """
    # Create agents
    draft_analyzer = create_draft_analyzer_agent(draft_path)
    linkedin_planner = create_linkedin_post_planner_agent()

    # Create tasks
    analyze_task = create_analyze_draft_task(draft_analyzer, draft_path)
    linkedin_task = create_linkedin_post_task(
        linkedin_planner,
        path_to_example_linkedin,
        context=[analyze_task],
    )

    return Crew(
        agents=[draft_analyzer, linkedin_planner],
        tasks=[analyze_task, linkedin_task],
        process=Process.sequential,
        verbose=True,
    )
