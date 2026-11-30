# Bug Reports — SauceDemo (`problem_user`)

- **Application Under Test:** [https://www.saucedemo.com](https://www.saucedemo.com)
- **Test Environment:** Chromium (Desktop) on Windows
- **Test Account:** `problem_user` / `secret_sauce`

These 3 reproducible defects were logged while testing SauceDemo's `problem_user` account across the inventory and checkout flows.

> **Triage Reference:**
> - **Severity** = Technical impact on functionality.
> - **Priority** = Urgency for the team to fix based on user/business impact.

---

## Bug Report 1

- **Bug ID:** `BUG-001`
- **Title:** Typing in the checkout "Last Name" field overwrites "First Name" and blocks checkout
- **Severity:** High (completely blocks the user from completing an order)
- **Priority:** High (directly stops customer purchases)
- **Steps to Reproduce:**
  1. Go to `https://www.saucedemo.com/`.
  2. Log in with username `problem_user` and password `secret_sauce`.
  3. Click **Add to cart** on `Sauce Labs Backpack`.
  4. Click the cart icon in the top-right corner, then click **Checkout**.
  5. Type `Alex` in the **First Name** field.
  6. Type `Taylor` in the **Last Name** field and `10001` in the **Zip/Postal Code** field.
  7. Click **Continue**.
- **Expected Result:**
  - **First Name** contains `Alex`, **Last Name** contains `Taylor`, and clicking **Continue** opens the Checkout Overview page (`/checkout-step-two.html`).
- **Actual Result:**
  - Typing in **Last Name** overwrites the **First Name** field with `Taylor` and leaves **Last Name** blank. Clicking **Continue** fails with `Error: Last Name is required`, making checkout impossible.

---

## Bug Report 2

- **Bug ID:** `BUG-002`
- **Title:** "Remove" button on the Products page does not remove items from the cart
- **Severity:** Medium (workaround exists by going to the Cart page, though core button fails)
- **Priority:** High (frustrating shopping experience on the main product page)
- **Steps to Reproduce:**
  1. Go to `https://www.saucedemo.com/`.
  2. Log in with username `problem_user` and password `secret_sauce`.
  3. On the Products page (`/inventory.html`), click **Add to cart** on `Sauce Labs Backpack`.
  4. Confirm the button changes to **Remove** and the cart badge shows `1`.
  5. Click the **Remove** button on `Sauce Labs Backpack`.
- **Expected Result:**
  - `Sauce Labs Backpack` is removed from the cart, the button changes back to **Add to cart**, and the cart badge clears.
- **Actual Result:**
  - Nothing happens when clicking **Remove**. The button stays as **Remove** and the cart badge remains stuck at `1`.

---

## Bug Report 3

- **Bug ID:** `BUG-003`
- **Title:** All 6 products display the same incorrect placeholder image on the Products page
- **Severity:** Medium (does not crash the page, but shoppers cannot see what they are buying)
- **Priority:** Medium (hurts customer trust and product clarity)
- **Steps to Reproduce:**
  1. Go to `https://www.saucedemo.com/`.
  2. Log in with username `problem_user` and password `secret_sauce`.
  3. Look at the product images for all 6 items on `/inventory.html`.
- **Expected Result:**
  - Each product shows its own matching product photo (backpack, bike light, t-shirt, jacket, onesie, red t-shirt).
- **Actual Result:**
  - Every product displays the exact same incorrect dog photo (`/assets/sl-404-Cq1a9k9X.jpg`).
