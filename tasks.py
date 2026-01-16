"""CrewAI Tasks for content planning workflow."""

from crewai import Task, Agent

from models import Thread, LinkedInPost


def create_analyze_draft_task(agent: Agent, draft_path: str) -> Task:
    """Create the Draft Analysis task.

    The Draft Analyzer extracts key sections, takeaways, and media references
    from the blog post.
    """
    return Task(
        description=f"""Analyze the blog post draft located at {draft_path}.

Your task is to:
1. Identify the main topic and thesis of the blog post
2. Extract all key sections and their main points
3. List the most important takeaways (3-5 key insights)
4. Identify any code snippets, images, or media references
5. Note any statistics, quotes, or compelling data points
6. Summarize the target audience and tone of the content

Provide a comprehensive analysis that can be used to create
engaging social media content for both Twitter and LinkedIn.""",
        expected_output="""A detailed analysis containing:
- Main topic and thesis
- List of key sections with summaries
- 3-5 key takeaways
- Media references (images, code, diagrams)
- Notable quotes or statistics
- Target audience description""",
        agent=agent,
    )


def create_twitter_thread_task(
    agent: Agent, path_to_example_threads: str, context: list[Task] = None
) -> Task:
    """Create the Twitter Thread Planning task.

    The Twitter Thread Planner turns the analyzed blog into a structured
    Twitter thread.
    """
    return Task(
        description=f"""Using the blog analysis, create an engaging Twitter thread.

Reference example threads at {path_to_example_threads} for style inspiration.

Guidelines:
1. Start with a powerful hook tweet that grabs attention
2. Break down complex ideas into digestible tweets (max 280 chars each)
3. Use numbered tweets for easy reading (1/, 2/, etc.)
4. Include calls to action (retweet, follow, etc.)
5. Suggest relevant media for key tweets (screenshots, diagrams, code)
6. End with a summary and call to action
7. Keep the thread between 5-12 tweets for optimal engagement

Make the thread educational yet entertaining, using conversational language
that resonates with tech audiences on Twitter.""",
        expected_output="""A structured Twitter thread with:
- Hook tweet clearly marked
- Numbered content tweets
- Media suggestions for each tweet where applicable
- Final call-to-action tweet""",
        agent=agent,
        context=context or [],
        output_pydantic=Thread,
    )


def create_linkedin_post_task(
    agent: Agent, path_to_example_linkedin: str, context: list[Task] = None
) -> Task:
    """Create the LinkedIn Post Planning task.

    The LinkedIn Post Planner creates a long-form LinkedIn post optimized
    for professional audiences.
    """
    return Task(
        description=f"""Using the blog analysis, create a compelling LinkedIn post.

Reference example posts at {path_to_example_linkedin} for style inspiration.

Guidelines:
1. Start with a strong hook in the first 2-3 lines (visible before "see more")
2. Use short paragraphs and line breaks for readability
3. Include personal insights or experiences where relevant
4. Add 3-5 relevant hashtags at the end
5. Include a clear call to action
6. Suggest an appropriate image or visual to accompany the post
7. Keep a professional yet conversational tone
8. Aim for 1000-1500 characters for optimal engagement

The post should establish thought leadership while remaining accessible
and engaging for professional audiences.""",
        expected_output="""A complete LinkedIn post with:
- Attention-grabbing hook
- Well-structured body content
- Relevant hashtags
- Call to action
- Media recommendation""",
        agent=agent,
        context=context or [],
        output_pydantic=LinkedInPost,
    )
