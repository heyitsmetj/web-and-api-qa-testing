# Manual Web Testing & REST API Testing Portfolio

A clean, beginner-friendly Quality Engineering portfolio project showing hands-on **manual web testing** and **REST API testing** skills using real demo applications.

---

## Project Structure

```text
.
├── README.md
├── manual-testing/
│   ├── saucedemo_test_cases.csv          # 15 test cases (opens cleanly in Excel)
│   ├── saucedemo_test_cases.md           # Readable Markdown copy of the 15 test cases
│   └── sample_bug_reports.md             # 3 verified bug report examples from SauceDemo
└── api-testing/
    ├── jsonplaceholder_postman_collection.json  # Importable Postman collection (5 requests)
    └── test_api.py                              # Zero-dependency Python script running the 5 API checks
```

---

## What Was Tested

### 1. Manual Web Testing — [SauceDemo](https://www.saucedemo.com)
- **15 functional & negative test cases** verified live in the browser:
  - **Login:** valid login (`standard_user`), wrong password, locked-out user (`locked_out_user`), and empty fields.
  - **Shopping Cart:** adding one item, adding multiple items and checking the badge count, and removing an item.
  - **Product Sorting:** sorting by Name (Z to A), Price (low to high), and Price (high to low).
  - **Checkout:** missing First Name, missing Last Name, missing Postal Code, and completing a full order.
- **3 realistic bug reports** documented in [`manual-testing/sample_bug_reports.md`](./manual-testing/sample_bug_reports.md), reproduced on SauceDemo's built-in `problem_user` test account.

### 2. REST API Testing — [JSONPlaceholder (`/posts`)](https://jsonplaceholder.typicode.com/posts)
- **5 API checks** implemented in both **Postman** and **Python**:
  1. `GET /posts` — checks status `200` and that the list of posts is not empty.
  2. `GET /posts/1` — checks status `200` and that `userId`, `id`, `title`, and `body` fields exist.
  3. `GET /posts/99999` — negative test checking status `404` for a post that does not exist.
  4. `POST /posts` — creates a new post, checks status `201`, and verifies the sent `title` is returned.
  5. `DELETE /posts/1` — deletes a post and checks status `200`.

---

## Quick Preview: Manual Test Cases

See the full details (preconditions, steps, test data, and exact observed results) in [`manual-testing/saucedemo_test_cases.md`](./manual-testing/saucedemo_test_cases.md) or open [`manual-testing/saucedemo_test_cases.csv`](./manual-testing/saucedemo_test_cases.csv) in Excel.

| Test ID | Feature | Scenario | Status |
| :--- | :--- | :--- | :--- |
| TC01 | Login | Valid login with `standard_user` | Pass |
| TC02 | Login | Invalid password shows mismatch error | Pass |
| TC03 | Login | Locked-out user (`locked_out_user`) is blocked | Pass |
| TC04 | Login | Empty username and password show required error | Pass |
| TC05 | Login | Valid username with empty password shows required error | Pass |
| TC06 | Shopping Cart | Add single item (`Sauce Labs Backpack`) to cart | Pass |
| TC07 | Shopping Cart | Add second item (`Sauce Labs Bike Light`) and verify badge `2` | Pass |
| TC08 | Shopping Cart | Remove item from cart page and verify badge updates to `1` | Pass |
| TC09 | Product Sorting | Sort products by Name (Z to A) | Pass |
| TC10 | Product Sorting | Sort products by Price (low to high) | Pass |
| TC11 | Product Sorting | Sort products by Price (high to low) | Pass |
| TC12 | Checkout Validation | Submit empty checkout form (missing First Name) | Pass |
| TC13 | Checkout Validation | Submit checkout form with missing Last Name | Pass |
| TC14 | Checkout Validation | Submit checkout form with missing Postal Code | Pass |
| TC15 | Checkout | Complete full checkout with valid details (`Thank you for your order!`) | Pass |

---

## How to Import & Run the Postman Collection

1. Open **Postman** (desktop app or web).
2. Click the **Import** button near the top-left of your workspace.
3. Drag and drop `api-testing/jsonplaceholder_postman_collection.json` (or browse to select it).
4. Open the imported **JSONPlaceholder Posts API Tests** collection in the left sidebar.
5. Click any request and press **Send**, then check the **Test Results** tab to see the automated checks pass.
   - To run all 5 requests at once, click the `...` menu next to the collection name and select **Run collection** -> **Run JSONPlaceholder Posts API Tests**.

---

## How to Run `test_api.py`

`api-testing/test_api.py` uses only Python's built-in libraries (`urllib` and `json`), so **no extra packages (`pip install`) are required**.

From the project root folder, run:

```bash
python api-testing/test_api.py
```

*(If `python` is not in your Windows `PATH`, run `py api-testing/test_api.py` or use the full path to your `python.exe`.)*

### Example Output

```text
Running JSONPlaceholder REST API Tests...
-------------------------------------------------------
[PASS] 1. GET /posts (all posts) -> status=200, posts_returned=100
[PASS] 2. GET /posts/1 (single post fields) -> status=200, fields_present=True
[PASS] 3. GET /posts/99999 (negative 404 check) -> status=404 (expected 404)
[PASS] 4. POST /posts (create new post) -> status=201, returned_title='QA Portfolio Test Post'
[PASS] 5. DELETE /posts/1 (delete post) -> status=200
-------------------------------------------------------
Summary: 5/5 tests passed.
```
