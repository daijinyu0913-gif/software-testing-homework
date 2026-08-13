"""Risk-based service tests for JSONPlaceholder posts."""

import requests
import pytest

from api_client import JsonPlaceholderClient
from validator import validate_post, validate_post_list


@pytest.fixture(scope="module")
def client() -> JsonPlaceholderClient:
    return JsonPlaceholderClient()


def test_get_post_success(client: JsonPlaceholderClient) -> None:
    post = client.get_post(1)

    assert validate_post(post)
    assert post["id"] == 1


def test_post_structure(client: JsonPlaceholderClient) -> None:
    post = client.get_post(1)

    assert {"userId", "id", "title", "body"}.issubset(post)
    assert isinstance(post["title"], str)
    assert isinstance(post["body"], str)


def test_get_posts_by_user(client: JsonPlaceholderClient) -> None:
    posts = client.get_posts_by_user(1)

    assert posts
    assert validate_post_list(posts, user_id=1)


def test_get_comments(client: JsonPlaceholderClient) -> None:
    comments = client.get_comments(1)

    assert comments
    assert all(comment["postId"] == 1 for comment in comments)
    assert all("email" in comment and "body" in comment for comment in comments)


@pytest.mark.parametrize("post_id", [1, 2, 3, 10, 50])
def test_get_multiple_posts(
    client: JsonPlaceholderClient, post_id: int
) -> None:
    post = client.get_post(post_id)

    assert validate_post(post)
    assert post["id"] == post_id


def test_create_post(client: JsonPlaceholderClient) -> None:
    created = client.create_post("Test title", "Test body", 1)

    assert created["title"] == "Test title"
    assert created["body"] == "Test body"
    assert created["userId"] == 1
    assert isinstance(created["id"], int)


def test_nonexistent_post_returns_404(
    client: JsonPlaceholderClient,
) -> None:
    with pytest.raises(requests.HTTPError) as error_info:
        client.get_post(999999)

    assert error_info.value.response.status_code == 404
