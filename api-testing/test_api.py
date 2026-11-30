"""
Simple REST API Test Script for JSONPlaceholder (/posts)

Uses only Python's built-in modules (no pip install needed) to run 5 basic API checks:
  1. GET /posts        -> Status 200 and non-empty list
  2. GET /posts/1      -> Status 200 and required fields (userId, id, title, body)
  3. GET /posts/99999  -> Status 404 (negative test for missing resource)
  4. POST /posts       -> Status 201 and response contains the sent title
  5. DELETE /posts/1   -> Status 200
"""

import json
import sys
import urllib.error
import urllib.request

BASE_URL = "https://jsonplaceholder.typicode.com/posts"


def send_request(url, method="GET", payload=None):
    """Send an HTTP request and return (status_code, parsed_json_or_text)."""
    headers = {"User-Agent": "QA-Portfolio-API-Test/1.0"}
    data = None

    if payload is not None:
        data = json.dumps(payload).encode("utf-8")
        headers["Content-Type"] = "application/json; charset=UTF-8"

    request = urllib.request.Request(url, data=data, headers=headers, method=method)

    try:
        with urllib.request.urlopen(request, timeout=15) as response:
            status = response.getcode()
            raw_body = response.read().decode("utf-8")
    except urllib.error.HTTPError as err:
        # HTTPError is raised for 4xx/5xx responses (such as 404 in negative tests).
        status = err.code
        raw_body = err.read().decode("utf-8")

    try:
        parsed_body = json.loads(raw_body) if raw_body else {}
    except json.JSONDecodeError:
        parsed_body = raw_body

    return status, parsed_body


def test_get_all_posts():
    status, body = send_request(BASE_URL, method="GET")
    passed = status == 200 and isinstance(body, list) and len(body) > 0
    detail = f"status={status}, posts_returned={len(body) if isinstance(body, list) else 0}"
    return passed, detail


def test_get_single_post():
    status, body = send_request(f"{BASE_URL}/1", method="GET")
    required_fields = {"userId", "id", "title", "body"}
    has_fields = isinstance(body, dict) and required_fields.issubset(body.keys())
    passed = status == 200 and has_fields
    detail = f"status={status}, fields_present={has_fields}"
    return passed, detail


def test_get_invalid_post():
    status, _ = send_request(f"{BASE_URL}/99999", method="GET")
    passed = status == 404
    detail = f"status={status} (expected 404)"
    return passed, detail


def test_create_post():
    new_post = {
        "title": "QA Portfolio Test Post",
        "body": "Testing POST endpoint with sample data.",
        "userId": 1,
    }
    status, body = send_request(BASE_URL, method="POST", payload=new_post)
    returned_title = body.get("title") if isinstance(body, dict) else None
    passed = status == 201 and returned_title == new_post["title"]
    detail = f"status={status}, returned_title={returned_title!r}"
    return passed, detail


def test_delete_post():
    status, _ = send_request(f"{BASE_URL}/1", method="DELETE")
    passed = status == 200
    detail = f"status={status}"
    return passed, detail


def main():
    tests = [
        ("1. GET /posts (all posts)", test_get_all_posts),
        ("2. GET /posts/1 (single post fields)", test_get_single_post),
        ("3. GET /posts/99999 (negative 404 check)", test_get_invalid_post),
        ("4. POST /posts (create new post)", test_create_post),
        ("5. DELETE /posts/1 (delete post)", test_delete_post),
    ]

    print("Running JSONPlaceholder REST API Tests...")
    print("-" * 55)

    passed_count = 0
    for name, test_fn in tests:
        try:
            passed, detail = test_fn()
        except Exception as exc:
            passed, detail = False, f"error={exc}"

        label = "PASS" if passed else "FAIL"
        if passed:
            passed_count += 1
        print(f"[{label}] {name} -> {detail}")

    print("-" * 55)
    print(f"Summary: {passed_count}/{len(tests)} tests passed.")

    sys.exit(0 if passed_count == len(tests) else 1)


if __name__ == "__main__":
    main()
