# Retail Checkout
Run `python billing.py` for the terminal menu. No external dependencies.
Run `python -m unittest discover -v` for tests. GitHub Actions runs the same command on push and pull request.
Bills are saved in bills.json. Bulk discount is 10% for at least five total units, membership discount is 5%, and both together are 15%.

## Refactoring
Before: if both conditions apply, use 15%; elif bulk, use 10%; elif member, use 5%; else use 0%.
After: start at zero and independently add 10% for bulk and 5% for membership. This avoids repeated conditions while preserving the discount rule.
