"""Main entry point for the CrewAI Content Planning Flow.

This module provides the entry point to run the content planning workflow.

Usage:
    # For Twitter thread generation
    python main.py

    # Or customize in the code:
    flow = CreateContentPlanningFlow()
    flow.state.blog_url = "https://example.com/blog-post"
    flow.state.post_type = "twitter"  # or "linkedin"
    flow.kickoff()
"""

from flow import CreateContentPlanningFlow
from models import ContentPlanningState


def run_twitter_flow(blog_url: str) -> None:
    """Run the flow for Twitter thread generation.

    Args:
        blog_url: URL of the blog post to convert into a Twitter thread.
    """
    print("=" * 60)
    print("Creating Content Planning Flow for Twitter")
    print("=" * 60)

    # Instantiate the flow
    flow = CreateContentPlanningFlow()

    # Set the state
    flow.state = ContentPlanningState(
        blog_url=blog_url,
        post_type="twitter",
    )

    # Execute the flow
    flow.kickoff()

    print("\n" + "=" * 60)
    print("Twitter Thread Generation Complete!")
    print("=" * 60)


def run_linkedin_flow(blog_url: str) -> None:
    """Run the flow for LinkedIn post generation.

    Args:
        blog_url: URL of the blog post to convert into a LinkedIn post.
    """
    print("=" * 60)
    print("Creating Content Planning Flow for LinkedIn")
    print("=" * 60)

    # Instantiate the flow
    flow = CreateContentPlanningFlow()

    # Set the state
    flow.state = ContentPlanningState(
        blog_url=blog_url,
        post_type="linkedin",
    )

    # Execute the flow
    flow.kickoff()

    print("\n" + "=" * 60)
    print("LinkedIn Post Generation Complete!")
    print("=" * 60)


def generate_flow_diagram() -> None:
    """Generate a visual plot of the flow execution sequence.

    CrewAI generates a flow diagram and saves it as crewai_flow.html.
    This visualization shows how each task connects within the workflow.
    """
    flow = CreateContentPlanningFlow()
    flow.plot("crewai_flow")
    print("Flow diagram saved as crewai_flow.html")


if __name__ == "__main__":
    # Example usage - replace with your blog URL
    BLOG_URL = "https://example.com/your-blog-post"

    # Generate flow diagram (optional)
    generate_flow_diagram()

    # Run the Twitter flow
    run_twitter_flow(BLOG_URL)

    # Or run the LinkedIn flow
    # run_linkedin_flow(BLOG_URL)
