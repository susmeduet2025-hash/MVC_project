// MODEL (frontend): backend-এর সাথে কথা বলে (fetch API)। এখানে HTML-এর কোনো কাজ নেই।
const StudentModel = {
  API_URL: "https://mvc-project-3-hyoj.onrender.com/student",

  async request(path, method = "GET", body = null) {
    let res;
    try {
      res = await fetch(this.API_URL + path, {
        method,
        headers: { "Content-Type": "application/json" },
        body: body ? JSON.stringify(body) : undefined,
      });
    } catch (err) {
      throw new Error("Backend-এ connect হচ্ছে না: " + err.message);
    }
    if (!res.ok) throw new Error(await this.errorText(res));
    return res.json();
  },

  getAll() { return this.request("/"); },                                  // GET
  getByRoll(roll) { return this.request("/" + encodeURIComponent(roll)); }, // GET
  create(data) { return this.request("/", "POST", data); },                // POST
  update(roll, data) { return this.request("/" + encodeURIComponent(roll), "PATCH", data); }, // PATCH
  remove(id) { return this.request("/" + id, "DELETE"); },                 // DELETE

  // FastAPI error: {detail: "text"} বা 422-এ {detail: [{loc, msg}, ...]}
  async errorText(res) {
    try {
      const body = await res.json();
      if (typeof body.detail === "string") return body.detail;
      if (Array.isArray(body.detail)) {
        return body.detail.map((d) => d.loc.slice(1).join(".") + ": " + d.msg).join(", ");
      }
    } catch (_) { /* json না হলে নিচের লাইন */ }
    return "Error " + res.status;
  },
};
