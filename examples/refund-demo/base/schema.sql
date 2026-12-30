CREATE TABLE customers (
  id    INTEGER PRIMARY KEY,
  name  TEXT NOT NULL,
  email TEXT
);

CREATE TABLE orders (
  id           INTEGER PRIMARY KEY,
  customer_id  INTEGER NOT NULL REFERENCES customers(id),
  total_satang INTEGER NOT NULL CHECK (total_satang > 0),
  status       TEXT NOT NULL DEFAULT 'paid',
  paid_at      TEXT NOT NULL
);
