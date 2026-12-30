export async function sendMail(client, to, body) {
  const res = await client.post("/send", { to, body });
  return { ok: res.status < 300, status: res.status };
}
