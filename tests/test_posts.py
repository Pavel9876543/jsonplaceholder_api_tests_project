"""Tests for the /posts endpoint of JSONPlaceholder API."""

import pytest


class TestPosts:
    """Test suite for basic CRUD operations on /posts."""

    required_post_keys = {"userId", "id", "title", "body"}

    def test_get_posts_list(
        self,
        http_session,
        base_url,
        request_timeout,
    ):
        """Check that GET /posts returns a list of posts."""
        response = http_session.get(
            f"{base_url}/posts",
            timeout=request_timeout,
        )

        assert response.status_code == 200

        posts = response.json()
        assert isinstance(posts, list)
        assert len(posts) > 0

        first_post = posts[0]
        assert self.required_post_keys.issubset(first_post.keys())
        assert isinstance(first_post["id"], int)
        assert isinstance(first_post["userId"], int)
        assert isinstance(first_post["title"], str)
        assert isinstance(first_post["body"], str)

    @pytest.mark.parametrize(
        "post_id, expected_user_id, expected_title",
        [
            (1, 1, "sunt aut facere repellat provident occaecati excepturi optio reprehenderit"),
            (2, 1, "qui est esse"),
            (10, 1, "optio molestias id quia eum"),
        ],
    )
    def test_get_post_by_id(
        self,
        http_session,
        base_url,
        request_timeout,
        post_id,
        expected_user_id,
        expected_title,
    ):
        """Check that GET /posts/{id} returns the expected post data."""
        response = http_session.get(
            f"{base_url}/posts/{post_id}",
            timeout=request_timeout,
        )

        assert response.status_code == 200

        post = response.json()
        assert self.required_post_keys == set(post.keys())
        assert post["id"] == post_id
        assert post["userId"] == expected_user_id
        assert post["title"] == expected_title
        assert isinstance(post["body"], str)
        assert post["body"]

    @pytest.mark.parametrize(
        "payload",
        [
            {
                "userId": 1,
                "title": "API test title",
                "body": "API test body",
            },
            {
                "userId": 7,
                "title": "Another test title",
                "body": "Another test body",
            },
        ],
    )
    def test_create_post(
        self,
        http_session,
        base_url,
        request_timeout,
        payload,
    ):
        """
        Check that POST /posts returns created-like data.

        JSONPlaceholder does not persist new posts, so this test validates
        only the response returned by the fake API.
        """
        response = http_session.post(
            f"{base_url}/posts",
            json=payload,
            timeout=request_timeout,
        )

        assert response.status_code == 201

        created_post = response.json()
        assert {"userId", "id", "title", "body"}.issubset(created_post)
        assert isinstance(created_post["id"], int)
        assert created_post["userId"] == payload["userId"]
        assert created_post["title"] == payload["title"]
        assert created_post["body"] == payload["body"]

    @pytest.mark.parametrize(
        "post_id, payload",
        [
            (
                1,
                {
                    "userId": 1,
                    "id": 1,
                    "title": "Updated title",
                    "body": "Updated body",
                },
            ),
            (
                5,
                {
                    "userId": 1,
                    "id": 5,
                    "title": "Second updated title",
                    "body": "Second updated body",
                },
            ),
        ],
    )
    def test_update_post(
        self,
        http_session,
        base_url,
        request_timeout,
        post_id,
        payload,
    ):
        """Check that PUT /posts/{id} returns updated-like data."""
        response = http_session.put(
            f"{base_url}/posts/{post_id}",
            json=payload,
            timeout=request_timeout,
        )

        assert response.status_code == 200

        updated_post = response.json()
        assert self.required_post_keys == set(updated_post.keys())
        assert updated_post["id"] == post_id
        assert updated_post["userId"] == payload["userId"]
        assert updated_post["title"] == payload["title"]
        assert updated_post["body"] == payload["body"]

    @pytest.mark.parametrize("post_id", [1, 10, 100])
    def test_delete_post(
        self,
        http_session,
        base_url,
        request_timeout,
        post_id,
    ):
        """Check that DELETE /posts/{id} returns a successful response."""
        response = http_session.delete(
            f"{base_url}/posts/{post_id}",
            timeout=request_timeout,
        )

        assert response.status_code == 200
        assert response.json() == {}

    @pytest.mark.parametrize("post_id", [0, 101, 999999])
    def test_get_nonexistent_post(
        self,
        http_session,
        base_url,
        request_timeout,
        post_id,
    ):
        """Check that GET /posts/{id} returns 404 for nonexistent posts."""
        response = http_session.get(
            f"{base_url}/posts/{post_id}",
            timeout=request_timeout,
        )

        assert response.status_code == 404
        assert response.json() == {}
