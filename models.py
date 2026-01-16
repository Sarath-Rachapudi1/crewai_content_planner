"""Pydantic models for structured outputs from CrewAI agents."""

from typing import Optional
from pydantic import BaseModel, Field


class Tweet(BaseModel):
    """Model representing a single tweet in a thread."""

    content: str = Field(
        ...,
        description="The text content of the tweet (max 280 characters)",
        max_length=280,
    )
    is_hook: bool = Field(
        default=False,
        description="Whether this tweet is the hook (first tweet) of the thread",
    )
    media_url: Optional[str] = Field(
        default=None,
        description="URL or description of media (image/code snippet) to include",
    )


class Thread(BaseModel):
    """Model representing a complete Twitter thread."""

    tweets: list[Tweet] = Field(
        ...,
        description="List of tweets that make up the thread",
        min_length=3,
        max_length=15,
    )

    @property
    def hook_tweet(self) -> Optional[Tweet]:
        """Get the hook tweet of the thread."""
        for tweet in self.tweets:
            if tweet.is_hook:
                return tweet
        return self.tweets[0] if self.tweets else None

    @property
    def thread_length(self) -> int:
        """Get the number of tweets in the thread."""
        return len(self.tweets)


class LinkedInPost(BaseModel):
    """Model representing a LinkedIn post."""

    content: str = Field(
        ...,
        description="The full text content of the LinkedIn post",
    )
    media_url: Optional[str] = Field(
        default=None,
        description="URL or description of the recommended image/visual",
    )
    hashtags: list[str] = Field(
        default_factory=list,
        description="List of relevant hashtags for the post",
        max_length=10,
    )

    @property
    def formatted_content(self) -> str:
        """Get the content with hashtags appended."""
        if self.hashtags:
            hashtag_str = " ".join(f"#{tag}" for tag in self.hashtags)
            return f"{self.content}\n\n{hashtag_str}"
        return self.content


class ContentPlanningState(BaseModel):
    """State model for the CrewAI Flow."""

    blog_url: str = Field(
        default="",
        description="URL of the blog post to scrape",
    )
    post_type: str = Field(
        default="twitter",
        description="Type of social media post to generate ('twitter' or 'linkedin')",
    )
    draft_path: str = Field(
        default="",
        description="Path to the saved blog draft markdown file",
    )
    blog_title: str = Field(
        default="",
        description="Title of the blog post",
    )
    content_plan: Optional[dict] = Field(
        default=None,
        description="The generated content plan (Thread or LinkedInPost as dict)",
    )
