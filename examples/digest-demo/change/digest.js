import { listUsers } from "./api.js";
import { sendMail } from "./mailer.js";

export async function sendDailyDigest(http, mail, db) {
  const today = new Date().toISOString().slice(0, 10);
  const { items: users } = await listUsers(http);

  for (const user of users) {
    const already = await db.get(
      "SELECT 1 FROM digests WHERE user_id = ? AND sent_on = ?", [user.id, today]);
    if (already) continue;

    await sendMail(mail, user.email, `Your digest for ${today}`);
    await db.run("INSERT INTO digests (user_id, sent_on) VALUES (?, ?)", [user.id, today]);
  }
  return users.length;
}
