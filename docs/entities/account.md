# Account

## Attributes
- `id`: Unique identifier (PK)
- `email`: Login credential (unique)
- `password_hash`: Stored authentication credential
- `name`: Display name
- `created_at`: Timestamp of registration

## Role Behavior
- Single login (`email` + `password`).
- Every account acts as a **Customer** by default, and can add multiple **Merchant** or **Employee** profiles.
