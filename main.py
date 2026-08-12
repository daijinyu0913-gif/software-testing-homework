"""Run a short demonstration of the JSONPlaceholder client."""

import requests

from api_client import JsonPlaceholderClient


def main() -> None:
    client = JsonPlaceholderClient()
    try:
        post = client.get_post(1)
        print("Post 1:", post)

        posts = client.get_posts_by_user(1)
        print("Number of posts for user 1:", len(posts))

        created = client.create_post(
            title="Software testing experiment",
            body="A simulated post created through JSONPlaceholder.",
            user_id=1,
        )
        print("Created post (simulated):", created)
    except requests.RequestException as error:
        print(f"API request failed: {error}")


if __name__ == "__main__":
    main()
