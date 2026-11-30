# Web & REST API QA Testing

End-to-end **manual web testing** for an e-commerce storefront ([SauceDemo](https://www.saucedemo.com)) paired with **automated REST API validation** ([JSONPlaceholder](https://jsonplaceholder.typicode.com/posts)) using Postman and Python.

---

## Repository Structure

```text
.
├── manual-testing/
│   ├── saucedemo_test_cases.csv                  # 15 structured test cases (Excel-ready)
│   ├── saucedemo_test_cases.md                   # Markdown copy of the 15 test cases
│   └── sample_bug_reports.md                     # 3 reproducible defects logged on problem_user
├── api-testing/
│   ├── jsonplaceholder_postman_collection.json   # Importable Postman v2.1 collection (5 requests)
│   └── test_api.py                               # Standard-library Python CLI test runner
├── LICENSE
└── README.md
```

---

## Test Coverage

### 1. Manual Web Testing — [SauceDemo](https://www.saucedemo.com)
- **15 functional and negative test cases** (`15/15 Pass` on `standard_user` and `locked_out_user`):
  - **Authentication:** valid login, wrong password, locked-out user, empty username/password validation.
  - **Shopping Cart:** single and multi-item addition, cart badge counter updates, item removal.
  - **Product Sorting:** Name (Z to A), Price (low to high), Price (high to low).
  - **Checkout:** required field validation (First Name, Last Name, Postal Code) and complete order confirmation (`$29.99` subtotal + `$2.40` tax = `$32.39`).
- **3 reproducible bug reports** in [`manual-testing/sample_bug_reports.md`](./manual-testing/sample_bug_reports.md), documented with Severity, Priority, Steps to Reproduce, Expected Result, and Actual Result after testing SauceDemo's `problem_user` account.

### 2. REST API Testing — [JSONPlaceholder (`/posts`)](https://jsonplaceholder.typicode.com/posts)
- **5 automated endpoint checks** implemented in both **Postman** and **Python**:
  1. `GET /posts` — verifies HTTP `200`, JSON `Content-Type`, and a non-empty list.
  2. `GET /posts/1` — verifies HTTP `200`, JSON `Content-Type`, and required fields (`userId`, `id`, `title`, `body`).
  3. `GET /posts/99999` — negative test confirming HTTP `404` for a non-existent resource.
  4. `POST /posts` — sends a JSON payload, verifies HTTP `201`, and confirms the submitted `title` is returned.
  5. `DELETE /posts/1` — verifies HTTP `200`.

---

## Manual Test Cases Overview

Full preconditions, step-by-step actions, test data, and observed results are in [`manual-testing/saucedemo_test_cases.md`](./manual-testing/saucedemo_test_cases.md) and [`manual-testing/saucedemo_test_cases.csv`](./manual-testing/saucedemo_test_cases.csv).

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

## Running the Postman Collection

1. Open **Postman** and click **Import**.
2. Select `api-testing/jsonplaceholder_postman_collection.json`.
3. Open **JSONPlaceholder Posts API Tests** in the sidebar.
4. Click **Send** on any request and inspect the **Test Results** tab, or select **Run collection** from the collection menu to execute all 5 requests together.

---

## Running the Python API Test Suite

`api-testing/test_api.py` uses only Python's built-in modules (`urllib`, `json`, `time`), so no `pip install` is required.

```bash
python api-testing/test_api.py
```

### Sample Output

```text
Running JSONPlaceholder REST API checks...
--------------------------------------------------------------------
[PASS] 1. GET /posts (list all posts)             status=200, count=100, json=True (184 ms)
[PASS] 2. GET /posts/1 (single post schema)       status=200, schema_valid=True, id=1 (92 ms)
[PASS] 3. GET /posts/99999 (negative 404 check)   status=404 (expected 404) (88 ms)
[PASS] 4. POST /posts (create post)               status=201, returned_title='Verify order status update endpoint' (165 ms)
[PASS] 5. DELETE /posts/1 (delete post)           status=200 (110 ms)
--------------------------------------------------------------------
Summary: 5/5 checks passed.
```
