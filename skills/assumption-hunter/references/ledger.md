# The ledger: `.assumptions.md`

Some assumptions can't be checked from code. Someone on the team knows that the partner API returns UTC, or that no customer has two active plans. The ledger keeps those answers in the repo, so nobody is asked twice and the answer comes up again when the code under it changes.

## Format

One entry per assumption, in `.assumptions.md` at the repo root:

```markdown
# Assumptions

Facts this code relies on that the code can't prove. Kept by Assumption Hunter; edit freely.

- **Payment provider accepts refunds for 180 days**
  - Source: Nan, from the provider contract, 2026-12-30
  - Breaks: refunds on older orders fail after we mark them refunded
  - Watch: `refunds.py`, `gateway.py`
  - Checked at: `a1b2c3d`
```

- **Source** is who or what confirmed it, and when. Use the name the user gives, or a role. Never fill in a name yourself.
- **Watch** lists the files whose changes could make the entry stale.
- **Checked at** is the commit it was confirmed against, from `git rev-parse --short HEAD`.

Leave out secrets, credentials, and customer data, since this file is committed.

## Reading it

Use only entries relevant to the scope. For each one:

1. Run `git log --oneline <checked-at>..HEAD -- <watched files>`, and check whether the current change touches those files.
2. **Nothing changed:** treat it as confirmed. List it under Holds as `confirmed by <source>, not enforced`.
3. **Something changed:** read that change. If the entry still stands, say so. If it might not, report it as UNPROVEN and say what changed.
4. **Commit not found** (rebase, squash, shallow clone): say the age can't be checked and use the date.

Code beats the ledger. If the code contradicts an entry, the assumption is BROKEN and the entry is wrong.

If the change under review also adds or edits ledger entries, don't use those entries as evidence. A change can't vouch for itself. Tell the user the entry needs someone to confirm it.

## Writing to it

Write only after the user agrees, and only for facts code can't prove. If a constraint, guard, or test could enforce it, suggest that instead, because enforcement doesn't go stale.

A guess is not a confirmation. If the user says "I think so", record it with `Source: unconfirmed, <who>` and keep reporting it as UNPROVEN.

Update an existing entry rather than adding a second one for the same fact.
