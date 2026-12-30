CREATE TABLE digests (
  user_id  INTEGER NOT NULL,
  sent_on  DATE NOT NULL,
  opened   BOOLEAN NOT NULL DEFAULT false
);
