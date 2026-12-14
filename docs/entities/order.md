# Order

## Attributes
- `id`: Unique identifier (PK)
- `slot_id`: Target time slot (`FK -> Slot.id`)
- `customer_account_id`: Customer placing the reservation (`FK -> Account.id`)
- `status`: `pending` -> `matched` (or `cancelled`)
- `created_at`: Timestamp of reservation

## Constraints & Relationships
- Links a customer `Account` to a `Slot` (`N:1`).
- A single customer account cannot place duplicate active reservations on the same `Slot` (`UNIQUE(slot_id, customer_account_id)`).
