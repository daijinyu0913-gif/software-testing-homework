"""Validation helpers for JSONPlaceholder post data."""

from typing import Any, Dict, List, Optional


REQUIRED_POST_FIELDS = {"userId", "id", "title", "body"}


def validate_post(post: Any) -> bool:
    """Return whether *post* has the expected fields and field types."""
    if not isinstance(post, dict):
        return False
    if not REQUIRED_POST_FIELDS.issubset(post):
        return False
    return (
        isinstance(post["userId"], int)
        and isinstance(post["id"], int)
        and isinstance(post["title"], str)
        and isinstance(post["body"], str)
    )


def validate_post_list(posts: Any, user_id: Optional[int] = None) -> bool:
    """Validate a post list and, optionally, its user filtering."""
    if not isinstance(posts, list):
        return False
    if not all(validate_post(post) for post in posts):
        return False
    return user_id is None or all(post["userId"] == user_id for post in posts)
