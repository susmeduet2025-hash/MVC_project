// CONTROLLER (frontend): button/form-এর event ধরে, Model থেকে data এনে View-কে দেখাতে বলে।
const StudentController = {
  editingRoll: null, // null = Add mode, নইলে যে roll edit হচ্ছে

  init() {
    const { form, cancel, findForm } = StudentView.el;
    form.addEventListener("submit", (e) => { e.preventDefault(); this.save(); });
    cancel.addEventListener("click", () => this.cancelEdit());
    findForm.addEventListener("submit", (e) => { e.preventDefault(); this.find(); });
    this.loadStudents();
  },

  // READ: সব student এনে table আঁকা
  async loadStudents() {
    try {
      const students = await StudentModel.getAll();
      StudentView.renderTable(students, (s) => this.startEdit(s), (s) => this.remove(s));
    } catch (err) {
      console.warn("Backend চালু নেই:", err.message); // পেজ খোলার সময় alert দেখাই না
    }
  },

  // CREATE বা UPDATE (editingRoll দেখে ঠিক হয়)
  async save() {
    const data = StudentView.getFormData();
    const isEdit = this.editingRoll !== null;
    StudentView.setSubmitting(true);
    try {
      if (isEdit) {
        delete data.roll; // update-এ roll পাঠানো হয় না
        await StudentModel.update(this.editingRoll, data);
      } else {
        await StudentModel.create(data);
      }
      StudentView.showMessage(isEdit ? "Student updated" : "Student added", "success");
      this.cancelEdit();
      StudentView.clearFindResult();
      this.loadStudents();
    } catch (err) {
      StudentView.showMessage(err.message, "danger");
    } finally {
      StudentView.setSubmitting(false);
    }
  },

  // UPDATE mode: form-এ পুরনো data বসানো
  startEdit(s) {
    this.editingRoll = s.roll;
    StudentView.fillForm(s);
  },

  cancelEdit() {
    this.editingRoll = null;
    StudentView.resetForm();
  },

  // DELETE
  async remove(s) {
    if (!confirm(`Delete ${s.name} (roll ${s.roll})?`)) return;
    try {
      await StudentModel.remove(s.id);
      StudentView.showMessage("Student deleted", "success");
      StudentView.clearFindResult();
      if (this.editingRoll === s.roll) this.cancelEdit();
      this.loadStudents();
    } catch (err) {
      StudentView.showMessage(err.message, "danger");
    }
  },

  // FIND: roll দিয়ে একজনকে খোঁজা
  async find() {
    try {
      StudentView.showFound(await StudentModel.getByRoll(StudentView.el.findRoll.value.trim()));
    } catch (err) {
      StudentView.showNotFound(err.message);
    }
  },
};

StudentController.init();
