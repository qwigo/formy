import unittest

from formy.fields import CKEditor, StringField
from formy.form import Form


class FormTestCase(unittest.TestCase):

    def setUp(self):
        class ContactForm(Form):
            name = StringField(required=True)
            email = StringField(required=False)

        self.ContactForm = ContactForm

    def test_iteration_yields_all_fields(self):
        form = self.ContactForm(name='Alice', email='alice@example.com')
        self.assertEqual(len(list(form)), 2)

    def test_field_names_set_during_iteration(self):
        form = self.ContactForm(name='Alice', email='')
        names = {field.name for field in form}
        self.assertIn('name', names)
        self.assertIn('email', names)

    def test_field_values_populated_from_data(self):
        form = self.ContactForm(name='Alice')
        values = {field.name: field.value for field in form}
        self.assertEqual(values['name'], 'Alice')

    def test_render_returns_non_empty_string(self):
        form = self.ContactForm(name='Alice')
        result = form.render()
        self.assertIsInstance(result, str)
        self.assertGreater(len(result), 0)

    def test_render_without_submit(self):
        form = self.ContactForm(name='Alice')
        result = form.render(include_submit=False)
        self.assertIsInstance(result, str)

    # C4: Static assets deduplication and determinism
    def test_render_static_assets_deduplicates(self):
        """Duplicate static assets across fields must produce only one script tag."""
        class CKForm(Form):
            editor1 = CKEditor()
            editor2 = CKEditor()

        form = CKForm(editor1='text1', editor2='text2')
        result = form.render_static_assets()
        self.assertEqual(result.count('<script'), 1)

    def test_render_static_assets_is_deterministic(self):
        """render_static_assets must return the same string on repeated calls."""
        class CKForm(Form):
            editor1 = CKEditor()
            editor2 = CKEditor()

        form = CKForm(editor1='text1', editor2='text2')
        self.assertEqual(form.render_static_assets(), form.render_static_assets())
