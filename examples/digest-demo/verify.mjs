// Proves that the planted assumptions really break. Run: node verify.mjs
import { cpSync, mkdtempSync, rmSync } from "node:fs";
import { tmpdir } from "node:os";
import { dirname, join } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const dir = mkdtempSync(join(tmpdir(), "digest-"));
cpSync(join(here, "base"), dir, { recursive: true });
cpSync(join(here, "change"), dir, { recursive: true });
const { sendDailyDigest } = await import(pathToFileURL(join(dir, "digest.js")).href);

function world({ users, mailStatus = 200 }) {
  const all = Array.from({ length: users }, (_, i) => ({ id: i + 1, email: `u${i + 1}@example.com` }));
  const rows = new Set();
  const sent = [];
  return {
    sent,
    rows,
    http: {
      async get(url) {
        const q = new URL(url, "http://x").searchParams;
        const page = Number(q.get("page"));
        const limit = Number(q.get("limit"));
        const items = all.slice((page - 1) * limit, page * limit);
        return { body: { items, nextPage: page * limit < all.length ? page + 1 : null } };
      },
    },
    mail: { async post(_, m) { sent.push(m.to); return { status: mailStatus }; } },
    db: {
      async get(_, [id, day]) { return rows.has(`${id}|${day}`) ? { 1: 1 } : undefined; },
      async run(_, [id, day]) { rows.add(`${id}|${day}`); },
    },
  };
}

let failed = false;
function check(label, ok) {
  console.log((ok ? "ok    " : "FAIL  ") + label);
  if (!ok) failed = true;
}

let w = world({ users: 250 });
await sendDailyDigest(w.http, w.mail, w.db);
check(`completeness: 250 users, ${w.sent.length} got mail`, w.sent.length === 100);

w = world({ users: 1, mailStatus: 500 });
await sendDailyDigest(w.http, w.mail, w.db);
check("failure: mail server returned 500, user is still recorded as sent", w.rows.size === 1);

w = world({ users: 1 });
await Promise.all([
  sendDailyDigest(w.http, w.mail, w.db),
  sendDailyDigest(w.http, w.mail, w.db),
]);
check(`alone: two workers at once send ${w.sent.length} mails to one user`, w.sent.length === 2);

rmSync(dir, { recursive: true, force: true });
process.exit(failed ? 1 : 0);
