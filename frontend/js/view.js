// VIEW (frontend): পেজে কী দেখাবে (HTML বানানো, form, message)। fetch-এর কোনো কাজ নেই।
const StudentView = {
  el: {
    form: document.getElementById("student-form"),
    table: document.getElementById("student-table"),
    total: document.getElementById("total"),
    message: document.getElementById("message"),
    title: document.getElementById("form-title"),
    submit: document.getElementById("submit-btn"),
    cancel: document.getElementById("cancel-btn"),
    findForm: document.getElementById("find-form"),
    findRoll: document.getElementById("find-roll"),
    findResult: document.getElementById("find-result"),
    roll: document.getElementById("roll"),
  },
  FIELDS: ["name", "age", "mail", "roll", "session", "english_score", "math_score", "history_score"],

  // ---------- table ----------
  renderTable(students, onEdit, onDelete) {
    const { table, total } = this.el;
    table.replaceChildren();
    total.textContent = students.length + (students.length === 1 ? " student" : " students");

    if (students.length === 0) {
      const td = table.insertRow().insertCell();
      td.colSpan = 11;
      td.className = "text-center text-muted py-4";
      td.textContent = "No students yet";
      return;
    }
    students.forEach((s) => table.appendChild(this.buildRow(s, onEdit, onDelete)));
  },

  // textContent ব্যবহার করা হয়েছে, তাই data থেকে HTML inject হয় না (XSS safe)
  buildRow(s, onEdit, onDelete) {
    const tr = document.createElement("tr");
    [s.roll, s.name, s.age, s.mail, s.session, s.english_score, s.math_score,
     s.history_score, s.average].forEach((v) => {
      const td = document.createElement("td");
      td.textContent = v;
      tr.appendChild(td);
    });

    const commentTd = document.createElement("td");
    const badge = document.createElement("span");
    badge.className = "badge " + this.badgeClass(s.comment);
    badge.textContent = s.comment;
    commentTd.appendChild(badge);
    tr.appendChild(commentTd);

    const actions = document.createElement("td");
    actions.append(
      this.button("Edit", "btn-outline-primary", () => onEdit(s)),
      this.button("Delete", "btn-outline-danger ms-2", () => onDelete(s))
    );
    tr.appendChild(actions);
    return tr;
  },

  badgeClass(comment) {
    return { "Excellent": "bg-success", "Very Good": "bg-primary",
             "Good": "bg-info text-dark" }[comment] || "bg-danger";
  },

  button(text, cls, onClick) {
    const b = document.createElement("button");
    b.type = "button";
    b.className = "btn btn-sm " + cls;
    b.textContent = text;
    b.addEventListener("click", onClick);
    return b;
  },

  // ---------- form ----------
  getFormData() {
    const v = (id) => document.getElementById(id).value.trim();
    return {
      name: v("name"), age: Number(v("age")), mail: v("mail"), roll: v("roll"),
      session: v("session"), english_score: Number(v("english_score")),
      math_score: Number(v("math_score")), history_score: Number(v("history_score")),
    };
  },

  fillForm(s) {
    this.FIELDS.forEach((f) => (document.getElementById(f).value = s[f]));
    this.el.roll.disabled = true; // roll বদলানো যায় না
    this.el.title.textContent = "Edit Student (roll " + s.roll + ")";
    this.el.submit.textContent = "Update Student";
    this.el.cancel.classList.remove("d-none");
    window.scrollTo({ top: 0, behavior: "smooth" });
  },

  resetForm() {
    this.el.form.reset();
    this.el.roll.disabled = false;
    this.el.title.textContent = "Add New Student";
    this.el.submit.textContent = "Add Student";
    this.el.cancel.classList.add("d-none");
  },

  setSubmitting(busy) { this.el.submit.disabled = busy; }, // double click আটকায়

  // ---------- find ----------
  showFound(s) {
    this.setFindResult("success",
      `${s.name} | Roll ${s.roll} | Age ${s.age} | ${s.mail} | ${s.session} | ` +
      `English ${s.english_score}, Math ${s.math_score}, History ${s.history_score} | ` +
      `Average ${s.average} (${s.comment})`);
  },
  showNotFound(text) { this.setFindResult("danger", text); },
  clearFindResult() { this.el.findResult.replaceChildren(); },
  setFindResult(type, text) {
    const div = document.createElement("div");
    div.className = "alert alert-" + type + " mb-0";
    div.textContent = text;
    this.el.findResult.replaceChildren(div);
  },

  // ---------- message ----------
  messageTimer: null,
  showMessage(text, type) {
    const box = this.el.message;
    box.textContent = text;
    box.className = "alert alert-" + type;
    clearTimeout(this.messageTimer);
    this.messageTimer = setTimeout(() => box.classList.add("d-none"), 4000);
  },
};
