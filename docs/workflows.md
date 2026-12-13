# Workflows

## Initialization

See `concepts.md` for role and shop definitions.

Each role initializes its own information:

- **Customer:** Initializes their name.
- **Merchant:** Initializes their name and description, and registers the shops they manage one by one. A merchant can manage multiple shops and multiple employees.
- **Employee:** Initializes their name. An employee can work for multiple merchants at the same time, provided there are no shift conflicts.
