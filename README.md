# Assumption Hunter

**Your code believes things nobody checked. Find them before production does.**

[อ่านภาษาไทย](README.th.md) · MIT · No dependencies · Any language

![Example report: a refund function that looks fine turns out to refund the wrong amount, the wrong order, and up to three times](docs/example.svg)

*Example based on the [bundled demo](examples/refund-demo). You can run the code and watch each bug happen.*

## Install

In Claude Code:

```
/plugin marketplace add Meen223/assumption-hunter
/plugin install assumption-hunter@assumption-hunter
```

Then, on any branch, ask:

```
what is this branch assuming?
```

[Other ways to install](#other-ways-to-install)

## What it does

AI-written code reads cleanly even when it guessed your context wrong. Assumption Hunter reads your diff and asks one question of each step: *what must be true for this to work?* Then it goes looking for the answer in your schema, callers, and config.

- **It tries to prove itself wrong.** Before calling something broken, it looks for the guard that would make it fine, and reproduces the bug in a throwaway script when that's cheap and safe.
- **It finds bugs between the lines.** "Email can be empty" and "errors are retried" are both harmless. Together they refund a customer three times.
- **It says when it doesn't know.** You get UNPROVEN and the one question to ask, not a confident guess.
- **It remembers.** When someone answers, you can save it to `.assumptions.md`. The question stays closed until the code under it changes.

It doesn't edit your code or create files until you agree.

## Isn't this just code review?

| Code review | Assumption Hunter |
|---|---|
| "Is this code good?" | "What must be true for this code to work?" |
| Opinions and suggestions | A claim, a verdict, and a `file:line` |
| Looks at the change | Looks at what the change depends on |
| Starts fresh every time | Keeps what your team confirmed |

Use both. They catch different things.

## Things to ask

- `what is this branch assuming?`
- `hunt assumptions in src/billing/refund.ts`
- `I didn't write this code. What could I be wrong about?`
- `record that the partner API returns UTC, confirmed by the vendor today`

Any language works. It answers in yours.

## Try it on a bug you can't see

| Demo | Looks like | Can you spot it first? |
|---|---|---|
| [refund-demo](examples/refund-demo) (Python) | 15 lines that refund the latest order | Five broken assumptions |
| [digest-demo](examples/digest-demo) (JavaScript) | 17 lines that send a daily email | Three broken, and one trap |

```bash
git clone https://github.com/Meen223/assumption-hunter
cd assumption-hunter/examples/digest-demo
bash setup.sh /tmp/digest-demo     # on Windows, use Git Bash
cd /tmp/digest-demo && claude
```

Each demo has an `ANSWERS.md`, and a `verify` script that runs the code and shows the bugs.

## Other ways to install

Copy the skill to use it in all your projects:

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

To share it with your team, copy the same folder into `.claude/skills/` inside your project and commit it. Other agents that read `SKILL.md` can use the folder too.

## Limits

- It reads code. It can't see your production data or how a third-party API really behaves, so those come back UNPROVEN.
- It's an AI following a method. It can miss things or misjudge evidence, so check the cited lines before you act.
- It adds to tests and review. It doesn't replace them.

## What assumption burned you?

[Tell us in an issue](https://github.com/Meen223/assumption-hunter/issues/new?template=burned.md). The good ones go into the [catalog](skills/assumption-hunter/references/catalog.md), so the skill looks for them in everyone's code. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE). Free to use, change, and share, including at work.
