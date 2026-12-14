# Workflows

## Initialization

- **[Account](entities/account.md):** Registers with a unique email address, a password, and a display name. Every account can act as a customer by default and uses the same login for all its profiles.
- **[Merchant](entities/merchant.md):** An account can create multiple merchant profiles. Each profile has a merchant or shop name, belongs to one account, and can employ multiple employees.
- **[Employee](entities/employee.md):** Each employee profile links an account to a merchant. The profile's display name defaults to the account name. An account can have employee profiles at different merchants.

## Slot Booking & Matching Workflow

1. **Slot Creation (Merchant):** The merchant creates one-off [slots](entities/slot.md) in bulk (e.g., eight 60-minute slots for a workday). Each slot has a start time and a duration in minutes.
2. **Slot Application (Employee & Customer):**
   - **Employees** apply for open slots they are available to work. Each application creates a [shift](entities/shift.md) linked to the employee profile and slot. The backend rejects duplicate applications by the same employee profile for the same slot.
   - **Customers** reserve open slots they want to book. Each reservation creates a pending [order](entities/order.md) linked to the customer's account and slot. The backend rejects duplicate active reservations by the same account for the same slot.
3. **Matching (Merchant):** The merchant reviews applications and reservations for each slot and pairs one employee application with one pending order for that slot. Before matching, the backend checks for overlapping matched shifts across all employee profiles on the employee's account. A successful match moves the order to `matched` and finalizes the booking without extra confirmation.

The prototype stores the order status and the employee's slot application. Persisting which shift was matched to an order requires a link that the current schema does not yet provide.
