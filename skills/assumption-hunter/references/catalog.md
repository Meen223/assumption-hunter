# Assumption catalog

Prompts for finding assumptions, not a checklist to report on. Skip whatever doesn't apply.

| Kind | What code silently believes | Where the truth usually is |
|---|---|---|
| **Order** | Rows, map keys, files, or events arrive sorted. `[0]` is newest, `[-1]` is last | `ORDER BY`, backfill scripts, queue docs, directory listing calls |
| **Presence** | The value exists, the list isn't empty, the lookup finds a row | Schema nullability, old rows from before a migration, optional API fields |
| **Uniqueness** | One row per user, one active session, no duplicate names | Unique indexes, import code |
| **Units** | Cents or dollars, ms or seconds, bytes or characters, 0–1 or 0–100 | Both sides of the call. Compare them |
| **Time** | Server timezone, UTC, days of 24 hours, clocks that agree | Column types, how the value was written, container TZ |
| **Once** | Runs once, isn't retried, isn't double-clicked | Retry wrappers, webhook and queue delivery, cron overlap, HTTP client defaults |
| **Alone** | Nobody changes the data between read and write. Check-then-insert is safe | Unique constraints, transactions, locks, replica count |
| **Completeness** | The response has all the results, the write reached every row | Pagination, default limits, batch sizes, partial failure |
| **Size** | It fits in memory, in the column, in the timeout | Column widths, real row counts, payload limits |
| **Failure** | Errors raise, non-200 throws, failure leaves nothing half done | What the callee returns on failure, whether the caller reads it, swallowed exceptions |
| **Sequence** | Every step after an external effect succeeds | The gap between "sent" and "recorded as sent" |
| **Trust** | Input was validated, the caller owns this record | Middleware order, every route to the function, jobs and scripts that skip middleware |
| **Closed set** | These enum values are the only ones | Writers of that column, API versioning, `else` branches |
| **Text** | ASCII, one code point per character, case folding is simple, names have two parts | Sample data, collation, locales such as Thai or Turkish |
| **Environment** | The variable is set, the path is writable, prod has the same version as dev | Deploy config, CI, lockfile, Dockerfile |
| **Rollout** | Old and new code never run together, the migration ran first | Deploy order, cached payloads, jobs queued by the old version |

## Worth extra attention in AI-written code

- **A method or option that sounds right but may not exist** in the installed version. Check the installed source.
- **Conventions from other codebases**, such as assuming soft deletes, UTC, or camelCase here.
- **Tests that repeat the code's belief**, where the mock returns exactly the shape the code hoped for.
- **Defaults that hide a failure**, such as `?? 0` or `except: return []`. The hidden assumption is that empty and broken mean the same thing.
