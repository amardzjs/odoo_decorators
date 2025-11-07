from odoo import models, fields, api

class Student(models.Model):
    _name = 'school.student'
    _description = 'Student Information'

    # Basic fields
    name = fields.Char("Name", required=True)
    age = fields.Integer("Age")
    code = fields.Char("Code")

    # ============================================================
    # 1️⃣ EXAMPLE: override create() → customize creation behavior
    # ============================================================
    @api.model
    def create(self, vals):
        """This method is called automatically when a record is created."""
        print("🧩 @api.model → Custom create logic running...")

        # If no code is provided, give a default one
        if not vals.get('code'):
            vals['code'] = 'NEW-STUDENT'

        # Call the original ORM create() using super()
        record = super(Student, self).create(vals)
        print("✅ Student created:", record.name, record.code)
        return record


    # ============================================================
    # 2️⃣ EXAMPLE: a custom helper method (model-level)
    # ============================================================
    @api.model
    def say_hello(self):
        """A model-level method that doesn't need an existing record."""
        print("👋 Hello from the Student model!")
        return "Hello, Odoo learner!"


    # ============================================================
    # 3️⃣ EXAMPLE: a method that creates a record using env
    # ============================================================
    @api.model
    def create_demo_student(self):
        """Demonstrates using env['model'].create() to create a record."""
        print("🧱 Creating demo student...")
        demo_student = self.env['school.student'].create({
            'name': 'Demo Student',
            'age': 18,
        })
        return demo_student


    # ============================================================
    # 4️⃣ EXAMPLE: overriding default_get()
    # ============================================================
    @api.model
    def default_get(self, fields_list):
        """
        Called before opening a form to fill default values.
        You can change what appears by default when clicking 'Create'.
        """
        defaults = super(Student, self).default_get(fields_list)
        print("🧠 Default_get called for fields:", fields_list)

        # Set default values before the form opens
        defaults['age'] = 20
        defaults['code'] = 'TEMP'
        return defaults


    # ============================================================
    # 5️⃣ EXAMPLE: a model-level utility function (not record-specific)
    # ============================================================
    @api.model
    def count_students(self):
        """Returns how many students exist in the database."""
        count = self.search_count([])
        print(f"🎓 There are currently {count} students in the system.")
        return count
