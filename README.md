# Assumption Hunter

**Find out what your code is quietly believing, before production does.**

[อ่านภาษาไทย](README.th.md)

A free skill for Claude Code and other agents that read `SKILL.md`. It reads your diff, writes down the assumptions nobody wrote down, and checks each one against evidence in your repo.

```
✗ BROKEN    orders_for() returns orders oldest first
            → no ORDER BY (store.py:9), and a nightly job inserts old orders last (store.py:16)

? UNPROVEN  the provider accepts refunds for orders of any age
            → nothing in the repo settles it. Ask whoever owns the payment contract

✓ HOLDS     the customer exists
            → checked before every route runs (app.py:23)
```

## Why not just code review?

| Code review | Assumption Hunter |
|---|---|
| "Is this code good?" | "What must be true for this code to work?" |
| Opinions and suggestions | A claim, a verdict, and a `file:line` |
| Looks at the change | Looks at the callers, schema, and config the change depends on |
| Guesses when unsure | Says UNPROVEN and tells you how to settle it |

It suits AI-written code well: code that reads cleanly but was written by something that guessed your context.

## Install

**As a Claude Code plugin**

```
/plugin marketplace add Meen223/assumption-hunter
/plugin install assumption-hunter@assumption-hunter
```

**Or copy the skill** to use it in all your projects:

```bash
git clone https://github.com/Meen223/assumption-hunter
mkdir -p ~/.claude/skills
cp -r assumption-hunter/skills/assumption-hunter ~/.claude/skills/
```

Windows PowerShell:

```powershell
git clone https://github.com/Meen223/assumption-hunter
New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
Copy-Item -Recurse assumption-hunter\skills\assumption-hunter "$HOME\.claude\skills\"
```

To share it with your team, copy the same folder into `.claude/skills/` inside your project and commit it.

## Use

Ask in your own words, in any language:

- `what is this branch assuming?`
- `hunt assumptions in src/billing/refund.ts`
- `I didn't write this code. What could I be wrong about?`

It doesn't edit your code until you agree. After the report, it offers to lock broken assumptions with a constraint, a guard, or a test.

## Try the demo

The demo is a 15-line refund feature that looks fine and isn't.

```bash
cd examples/refund-demo
bash setup.sh /tmp/refund-demo     # on Windows, use Git Bash
cd /tmp/refund-demo && claude
```

Ask `what is this branch assuming?`, then compare with [the answers](examples/refund-demo/ANSWERS.md). `python verify.py` runs the code and proves each bug is real.

## Limits

- It reads code. It can't see your production data or how a third-party API really behaves, so those come back UNPROVEN.
- It's an AI following a method. It can miss things or misjudge evidence, so check the cited lines before you act.
- It adds to tests and review. It doesn't replace them.

## Contributing

The most useful contribution is an assumption that burned you. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE). Free to use, change, and share, including at work.
