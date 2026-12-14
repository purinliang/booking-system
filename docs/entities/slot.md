# Slot

## Attributes
- `id`: Unique identifier (PK)
- `merchant_id`: Shop/merchant that owns the slot (`FK -> Merchant.id`)
- `start_time`: Specific date and start timestamp (one-off)
- `duration_minutes`: Slot length in minutes (e.g., `60`)
- `created_at`: Timestamp of creation

## Relationships
- Belongs to one `Merchant` (`N:1`).
- Can receive multiple customer `Order` reservations (`1:N`).
- Can receive multiple employee `Shift` applications (`1:N`).
