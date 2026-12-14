# Employee

## Attributes
- `id`: Unique identifier (PK)
- `account_id`: Worker login account (`FK -> Account.id`)
- `merchant_id`: Employer reference (`FK -> Merchant.id`)
- `name`: Display name at this merchant (defaults to `Account.name`)
- `created_at`: Timestamp of registration

## Constraints & Relationships
- One `Account` can hold multiple `Employee` records across different merchants (`1:N`).
- Shifts across all `Employee` records sharing the same `account_id` must not conflict in time.
