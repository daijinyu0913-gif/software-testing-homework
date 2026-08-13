"""A small client for the JSONPlaceholder REST API."""

from typing import Any, Dict, List

import requests


class JsonPlaceholderClient:
    """Access the post endpoints used by the testing experiments."""

    def __init__(
        self,
        base_url: str = "https://jsonplaceholder.typicode.com",
        timeout: float = 5.0,
    ) -> None:
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout

    def get_post(self, post_id: int) -> Dict[str, Any]:
        response = requests.get(
            f"{self.base_url}/posts/{post_id}", timeout=self.timeout
        )
        response.raise_for_status()
        return response.json()

    def get_posts_by_user(self, user_id: int) -> List[Dict[str, Any]]:
        response = requests.get(
            f"{self.base_url}/posts",
            params={"userId": user_id},
            timeout=self.timeout,
        )
        response.raise_for_status()
        return response.json()

    def get_comments(self, post_id: int) -> List[Dict[str, Any]]:
        """Return comments belonging to a post."""
        response = requests.get(
            f"{self.base_url}/posts/{post_id}/comments",
            timeout=self.timeout,
        )
        response.raise_for_status()
        return response.json()

    def create_post(
        self, title: str, body: str, user_id: int
    ) -> Dict[str, Any]:
        response = requests.post(
            f"{self.base_url}/posts",
            json={"title": title, "body": body, "userId": user_id},
            timeout=self.timeout,
        )
        response.raise_for_status()
        return response.json()
