# Shift

## Attributes
- `id`: Unique identifier (PK)
- `slot_id`: Target time slot (`FK -> Slot.id`)
- `employee_id`: Employee applying for or assigned to the slot (`FK -> Employee.id`)
- `order_id`: Matched customer reservation (`FK -> Order.id`, nullable until matched by the merchant)
- `status`: `available` -> `matched` (or `cancelled`)
- `created_at`: Timestamp of submission

## Constraints & Relationships
- Links an `Employee` to a `Slot` (`N:1`), and pairs 1-to-1 with an `Order` once matched.
- A single employee cannot submit duplicate applications on the same `Slot` (`UNIQUE(slot_id, employee_id)`).
- Across all `Employee` profiles sharing the same `account_id`, `matched` shifts must not overlap in time (`[start_time, start_time + duration_minutes)`).
