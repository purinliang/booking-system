BEGIN;

CREATE TABLE orders (
    id BIGSERIAL PRIMARY KEY,
    slot_id BIGINT NOT NULL REFERENCES slots (id),
    customer_account_id BIGINT NOT NULL REFERENCES accounts (id),
    status TEXT DEFAULT 'pending',
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

COMMIT;
