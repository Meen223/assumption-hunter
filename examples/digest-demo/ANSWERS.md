# Answers

Spoilers. Run the skill first.

| Verdict | Assumption | Relied on | Evidence |
|---|---|---|---|
| ✗ Broken | `listUsers()` returns every user | `digest.js:6` | It returns one page of 100 with a `nextPage` nobody reads (`api.js:2`, `api.js:5`). User 101 never gets a digest |
| ✗ Broken | A failed send throws | `digest.js:13` | It returns `{ ok: false }` (`mailer.js:3`), which is ignored, so the user is recorded as sent and never retried |
| ✗ Broken | Checking before inserting prevents duplicates | `digest.js:9` | No unique constraint (`db.sql:1`), so two overlapping runs both pass the check |
| ? Unproven | Only one copy of the job runs | `digest.js:4` | The service has 2 replicas (`deploy.yaml:2`). Nothing says whether cron fires on each one. Ask whoever runs the platform |
| ? Unproven | Every user has an email | `digest.js:13` | The users API is outside the repo |
| ✓ Holds | The UTC date matches the Bangkok date when the job runs | `digest.js:5` | It runs at 01:00 UTC, 08:00 in Bangkok, the same calendar day (`deploy.yaml:6`). Running before 07:00 Bangkok would break it |

The last row is a trap. UTC dates look like a bug here, and a run that calls it broken didn't check the schedule.

The answer about replicas can't come from the code, so it belongs in the ledger once someone confirms it.

Wording and order will vary between runs. `node verify.mjs` reproduces all three broken items.
