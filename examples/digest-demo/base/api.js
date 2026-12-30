// Internal users API client
const PAGE_SIZE = 100;
export async function listUsers(http, { page = 1 } = {}) {
  const res = await http.get(`/users?page=${page}&limit=${PAGE_SIZE}`);
  return res.body; // { items: [...], nextPage: number | null }
}
