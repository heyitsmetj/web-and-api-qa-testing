"""
REST API test suite for JSONPlaceholder (/posts).

Uses Python's standard library (no external dependencies) to validate:
  1. GET /posts        -> 200 OK, JSON content type, non-empty list
  2. GET /posts/1      -> 200 OK, required schema fields (userId, id, title, body)
  3. GET /posts/99999  -> 404 Not Found (negative test for missing resource)
  4. POST /posts       -> 201 Created, response echoes submitted title
  5. DELETE /posts/1   -> 200 OK
"""

import json
import sys
import time
import urllib.error
import urllib.request

BASE_URL = "https://jsonplaceholder.typicode.com/posts"


def send_request(url, method="GET", payload=None):
    """Send an HTTP request and return (status_code, content_type, body, elapsed_ms)."""
    headers = {"User-Agent": "jsonplaceholder-api-tests/1.0"}
    data = None

    if payload is not None:
        data = json.dumps(payload).encode("utf-8")
        headers["Content-Type"] = "application/json; charset=UTF-8"

    request = urllib.request.Request(url, data=data, headers=headers, method=method)
    start = time.perf_counter()

    try:
        with urllib.request.urlopen(request, timeout=15) as response:
            status = response.getcode()
            content_type = response.headers.get("Content-Type", "")
            raw_body = response.read().decode("utf-8")
    except urllib.error.HTTPError as err:
        # HTTPError is expected for 4xx/5xx responses (such as 404 in negative tests).
        status = err.code
        content_type = err.headers.get("Content-Type", "") if err.headers else ""
        raw_body = err.read().decode("utf-8")

    elapsed_ms = int((time.perf_counter() - start) * 1000)

    try:
        parsed_body = json.loads(raw_body) if raw_body else {}
    except json.JSONDecodeError:
        parsed_body = raw_body

    return status, content_type, parsed_body, elapsed_ms


def test_get_all_posts():
    status, content_type, body, ms = send_request(BASE_URL, method="GET")
    is_json = "application/json" in content_type.lower()
    passed = status == 200 and is_json and isinstance(body, list) and len(body) > 0
    count = len(body) if isinstance(body, list) else 0
    return passed, f"status={status}, count={count}, json={is_json} ({ms} ms)"


def test_get_single_post():
    status, content_type, body, ms = send_request(f"{BASE_URL}/1", method="GET")
    required_fields = {"userId", "id", "title", "body"}
    is_json = "application/json" in content_type.lower()
    has_fields = isinstance(body, dict) and required_fields.issubset(body.keys())
    passed = status == 200 and is_json and has_fields and body.get("id") == 1
    return passed, f"status={status}, schema_valid={has_fields}, id={body.get('id') if isinstance(body, dict) else None} ({ms} ms)"


def test_get_invalid_post():
    status, _, _, ms = send_request(f"{BASE_URL}/99999", method="GET")
    passed = status == 404
    return passed, f"status={status} (expected 404) ({ms} ms)"


def test_create_post():
    new_post = {
        "title": "Verify order status update endpoint",
        "body": "Automated check confirming POST /posts returns submitted fields.",
        "userId": 1,
    }
    status, content_type, body, ms = send_request(BASE_URL, method="POST", payload=new_post)
    is_json = "application/json" in content_type.lower()
    returned_title = body.get("title") if isinstance(body, dict) else None
    passed = status == 201 and is_json and returned_title == new_post["title"]
    return passed, f"status={status}, returned_title={returned_title!r} ({ms} ms)"


def test_delete_post():
    status, _, _, ms = send_request(f"{BASE_URL}/1", method="DELETE")
    passed = status == 200
    return passed, f"status={status} ({ms} ms)"


def main():
    tests = [
        ("1. GET /posts (list all posts)", test_get_all_posts),
        ("2. GET /posts/1 (single post schema)", test_get_single_post),
        ("3. GET /posts/99999 (negative 404 check)", test_get_invalid_post),
        ("4. POST /posts (create post)", test_create_post),
        ("5. DELETE /posts/1 (delete post)", test_delete_post),
    ]

    print("Running JSONPlaceholder REST API checks...")
    print("-" * 68)

    passed_count = 0
    for name, test_fn in tests:
        try:
            passed, detail = test_fn()
        except Exception as exc:
            passed, detail = False, f"error={exc}"

        label = "PASS" if passed else "FAIL"
        if passed:
            passed_count += 1
        print(f"[{label}] {name:<42} {detail}")

    print("-" * 68)
    print(f"Summary: {passed_count}/{len(tests)} checks passed.")

    sys.exit(0 if passed_count == len(tests) else 1)


if __name__ == "__main__":
    main()
