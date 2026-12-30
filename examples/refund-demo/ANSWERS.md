# Answers

Spoilers. Run the skill first.

**Chain:** email can be null + the handler retries on any error → the refund is sent, the receipt line crashes, and the retry refunds again. Three refunds for one click.

| Verdict | Assumption | Relied on | Evidence |
|---|---|---|---|
| ✗ Broken | `gateway.refund()` takes satang | `refunds.py:10` | It formats the amount as THB with two decimals (`gateway.py:8`). A 500 THB order refunds 50,000 THB |
| ✗ Broken | The handler runs once per request | `refunds.py:10` | `with_retry` runs it up to 3 times (`app.py:13`, `app.py:25`), and nothing checks `status` first |
| ✗ Broken | Every customer has an email | `refunds.py:15` | The column is nullable (`schema.sql:4`) |
| ✗ Broken | The last row is the newest order | `refunds.py:8` | No `ORDER BY` (`store.py:9`), and the import adds old orders later (`store.py:16`) |
| ✗ Broken | The customer has at least one order | `refunds.py:8` | Only the customer is checked (`app.py:23`), so an empty list raises `IndexError` |
| ? Unproven | The provider accepts refunds for orders of any age | `refunds.py:10` | Nothing in the repo says |
| ✓ Holds | The customer exists | `refunds.py:14` | Checked before every route (`app.py:23`) |
| ✓ Holds | The amount is positive | `refunds.py:10` | `CHECK (total_satang > 0)` (`schema.sql:10`) |

Wording and order will vary between runs. A good run finds the unit mismatch, the ordering problem, and the chain.

`python verify.py` reproduces the chain, the unit mismatch, the ordering problem, and the empty-orders crash.
