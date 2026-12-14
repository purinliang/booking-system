# Merchant

## Attributes
- `id`: Unique identifier (PK)
- `account_id`: Owner login account (`FK -> Account.id`)
- `name`: Merchant / shop name
- `created_at`: Timestamp of registration

## Relationships
- Owned by one `Account` (`N:1` — one account can own multiple merchants).
- Employs multiple `Employee` profiles (`1:N`).
