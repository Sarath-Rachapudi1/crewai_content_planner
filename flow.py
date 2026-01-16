"""CrewAI Flow for content planning workflow.

This CrewAI Flow orchestrates the entire workflow by:
1. Scraping the blog post using FireCrawl.
2. Selecting the target platform (Twitter or LinkedIn).
3. Generating structured content using AI agents.
4. Saving the final content plan for future use.
"""

import json
import os
from pathlib import Path

from crewai.flow.flow import Flow, listen, router, start
from firecrawl import FirecrawlApp

from models import ContentPlanningState, Thread, LinkedInPost
from crew import create_twitter_planning_crew, create_linkedin_planning_crew


class CreateContentPlanningFlow(Flow[ContentPlanningState]):
    """Flow for creating content plans from blog posts.

    This flow:
    - Scrapes blog content dynamically using FireCrawl
    - Chooses the correct platform (Twitter or LinkedIn) using routing logic
    - Generates structured social media content with AI-driven agents
    - Saves the content plan for future use or manual review
    """

    @start()
    def scrape_blog(self) -> str:
        """Scrape the blog post using FireCrawl.

        FireCrawl scrapes the blog post and converts it into Markdown and HTML.
        The title is extracted from metadata (or a fallback ID is used).
        The content is saved locally at assets/{title}.md for later processing.
        """
        print(f"Scraping blog post: {self.state.blog_url}")

        # Initialize FireCrawl
        firecrawl = FirecrawlApp()

        # Scrape the blog post
        result = firecrawl.scrape_url(
            self.state.blog_url,
            params={"formats": ["markdown", "html"]},
        )

        # Extract title from metadata or generate fallback
        metadata = result.get("metadata", {})
        title = metadata.get("title", "")

        if not title:
            # Generate fallback ID from URL
            title = self.state.blog_url.split("/")[-1] or "untitled"

        # Clean title for filename
        clean_title = "".join(c if c.isalnum() or c in " -_" else "_" for c in title)
        clean_title = clean_title[:50]  # Limit length

        # Save content to assets folder
        assets_dir = Path("assets")
        assets_dir.mkdir(exist_ok=True)

        draft_path = assets_dir / f"{clean_title}.md"
        markdown_content = result.get("markdown", "")

        with open(draft_path, "w", encoding="utf-8") as f:
            f.write(markdown_content)

        # Update state
        self.state.draft_path = str(draft_path)
        self.state.blog_title = title

        print(f"Blog saved to: {draft_path}")
        print(f"Title: {title}")

        return self.state.post_type

    @router(scrape_blog)
    def select_platform(self) -> str:
        """Route to the appropriate content generation flow.

        If post_type == "twitter", the flow proceeds to generate a Twitter thread.
        If post_type == "linkedin", the flow creates a LinkedIn post.
        This ensures that only one of the content generation flows executes
        based on the user's selection.
        """
        print(f"Routing to: {self.state.post_type}")
        return self.state.post_type

    @listen("twitter")
    def twitter_draft(self) -> None:
        """Generate Twitter thread content.

        The Twitter Planning Crew accepts the blog draft and generates a
        structured Thread output.

        Each tweet is printed, showing:
        - The content of the tweet.
        - The associated media URLs (if any).
        """
        print("Generating Twitter thread...")

        # Create and run the Twitter planning crew
        crew = create_twitter_planning_crew(
            draft_path=self.state.draft_path,
            path_to_example_threads="reference_content/example_threads.md",
        )

        result = crew.kickoff()

        # Parse the structured output
        if hasattr(result, "pydantic") and result.pydantic:
            thread: Thread = result.pydantic
            print("\n=== Generated Twitter Thread ===\n")

            for i, tweet in enumerate(thread.tweets, 1):
                hook_marker = " [HOOK]" if tweet.is_hook else ""
                print(f"Tweet {i}{hook_marker}:")
                print(f"  Content: {tweet.content}")
                if tweet.media_url:
                    print(f"  Media: {tweet.media_url}")
                print()

            # Save to state
            self.state.content_plan = thread.model_dump()
        else:
            print("Warning: Could not parse structured output")
            self.state.content_plan = {"raw_output": str(result)}

    @listen("linkedin")
    def linkedin_draft(self) -> None:
        """Generate LinkedIn post content.

        The LinkedIn Planning Crew processes the blog and generates a
        structured LinkedInPost output.
        The generated LinkedIn post is printed for review.
        """
        print("Generating LinkedIn post...")

        # Create and run the LinkedIn planning crew
        crew = create_linkedin_planning_crew(
            draft_path=self.state.draft_path,
            path_to_example_linkedin="reference_content/example_linkedin.md",
        )

        result = crew.kickoff()

        # Parse the structured output
        if hasattr(result, "pydantic") and result.pydantic:
            post: LinkedInPost = result.pydantic
            print("\n=== Generated LinkedIn Post ===\n")
            print(f"Content:\n{post.content}\n")
            if post.media_url:
                print(f"Media: {post.media_url}")
            if post.hashtags:
                print(f"Hashtags: {' '.join(f'#{tag}' for tag in post.hashtags)}")

            # Save to state
            self.state.content_plan = post.model_dump()
        else:
            print("Warning: Could not parse structured output")
            self.state.content_plan = {"raw_output": str(result)}

    @listen("twitter", "linkedin")
    def save_content_plan(self) -> None:
        """Save the generated content plan to a JSON file.

        Once the content is generated, the plan is saved as a JSON file
        for later use.

        Uses the listen decorator with conditional OR logic - if either
        linkedin method or twitter method finishes execution, this method
        should run.
        """
        if not self.state.content_plan:
            print("No content plan to save")
            return

        # Create output directory
        output_dir = Path("output")
        output_dir.mkdir(exist_ok=True)

        # Generate filename
        clean_title = "".join(
            c if c.isalnum() or c in " -_" else "_" for c in self.state.blog_title
        )
        clean_title = clean_title[:50]

        filename = f"{clean_title}_{self.state.post_type}_plan.json"
        output_path = output_dir / filename

        # Save the content plan
        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(
                {
                    "blog_url": self.state.blog_url,
                    "blog_title": self.state.blog_title,
                    "post_type": self.state.post_type,
                    "draft_path": self.state.draft_path,
                    "content_plan": self.state.content_plan,
                },
                f,
                indent=2,
                ensure_ascii=False,
            )

        print(f"\nContent plan saved to: {output_path}")
