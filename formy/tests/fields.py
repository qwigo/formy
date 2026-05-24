import datetime
import inspect
import unittest
from valley.exceptions import ValidationException

from formy.fields import (
    BaseField,
    BooleanField,
    DateField,
    DateTimeField,
    EmailField,
    FloatField,
    IntegerField,
    SlugField,
    StringField,
    TextAreaField,
)


class FieldsTestCase(unittest.TestCase):

    def test_charfield(self):
        field = StringField(required=True, min_length=1, max_length=20)
        field.validate('String', 'field')
        self.assertRaises(ValidationException, field.validate, 11, 'field')
        self.assertRaises(ValidationException, field.validate, '', 'field')
        self.assertRaises(ValidationException, field.validate, '123456789012345678901234', 'field')
        self.assertRaises(ValidationException, field.validate, None, 'field')
        field = StringField(required=False, min_length=1, max_length=20)
        field.validate(None, 'field')

    def test_slugfield(self):
        field = SlugField(required=True, min_length=1, max_length=20)
        field.validate('some-slug', 'field')
        self.assertRaises(ValidationException, field.validate, 'not a slug', 'field')
        self.assertRaises(ValidationException, field.validate, '', 'field')
        self.assertRaises(ValidationException, field.validate, '123456789012345678901234', 'field')
        self.assertRaises(ValidationException, field.validate, None, 'field')
        field = SlugField(required=False, min_length=1, max_length=20)
        field.validate(None, 'field')

    def test_emailfield(self):
        field = EmailField(required=True)
        field.validate('you@you.com', 'field')
        self.assertRaises(ValidationException, field.validate, 'not a email', 'field')
        self.assertRaises(ValidationException, field.validate, '', 'field')
        self.assertRaises(ValidationException, field.validate, None, 'field')
        field = EmailField(required=False)
        field.validate(None, 'field')

    def test_integerfield(self):
        field = IntegerField(required=True, min_value=1, max_value=20)
        field.validate(1, 'field')
        self.assertRaises(ValidationException, field.validate, 'not a integer', 'field')
        self.assertRaises(ValidationException, field.validate, '', 'field')
        self.assertRaises(ValidationException, field.validate, 100, 'field')
        self.assertRaises(ValidationException, field.validate, None, 'field')
        field = IntegerField(required=False, min_value=1, max_value=20)
        field.validate(None, 'field')

    def test_floatfield(self):
        field = FloatField(required=True)
        field.validate(1.0, 'field')
        self.assertRaises(ValidationException, field.validate, 'not a integer', 'field')
        self.assertRaises(ValidationException, field.validate, '', 'field')
        self.assertRaises(ValidationException, field.validate, None, 'field')
        field = FloatField(required=False)
        field.validate(None, 'field')

    def test_booleanfield(self):
        field = BooleanField(required=True)
        field.validate(False, 'field')
        field.validate(True, 'field')
        self.assertRaises(ValidationException, field.validate, 11, 'field')
        field = BooleanField(required=False)
        field.validate(None, 'field')

    def test_datefield(self):
        field = DateField(required=True)
        field.validate(datetime.date(2017, 1, 1), 'field')
        field.validate('2017-01-10', 'field')
        field.validate(datetime.datetime.now(), 'field')
        self.assertRaises(ValidationException, field.validate, 'January 2, 2017', 'field')
        self.assertRaises(ValidationException, field.validate, '', 'field')
        self.assertRaises(ValidationException, field.validate, '10-10-2017', 'field')
        self.assertRaises(ValidationException, field.validate, None, 'field')
        field = DateField(required=False, min_value=1, max_value=20)
        field.validate(None, 'field')

    def test_datetimefield(self):
        field = DateTimeField(required=True)
        field.validate(datetime.datetime.now(), 'field')
        self.assertRaises(ValidationException, field.validate, 'January 2, 2017 10:10:20', 'field')
        self.assertRaises(ValidationException, field.validate, '', 'field')
        self.assertRaises(ValidationException, field.validate, '10-10-2017 10:10:20', 'field')
        self.assertRaises(ValidationException, field.validate, None, 'field')
        field = DateTimeField(required=False)
        field.validate(None, 'field')

    # C1: Mutable default validators
    def test_validators_default_is_none(self):
        """The default value for validators must be None, not a mutable list."""
        sig = inspect.signature(BaseField.__init__)
        default = sig.parameters['validators'].default
        self.assertIsNone(default)

    def test_validators_default_not_polluted_between_instances(self):
        """Creating multiple fields must not mutate the shared default validators argument."""
        sig = inspect.signature(BaseField.__init__)
        default = sig.parameters['validators'].default
        if default is inspect.Parameter.empty or default is None:
            return
        initial_len = len(default)
        for _ in range(3):
            StringField(required=True)
        self.assertEqual(len(default), initial_len)

    # C3: Validators must be an ordered collection
    def test_validators_are_list_not_set(self):
        """Validators must be stored as a list to preserve execution order."""
        field = StringField(required=True, min_length=1, max_length=20)
        self.assertIsInstance(field.validators, list)

    def test_validators_not_shared_between_instances(self):
        """Two field instances must have independent validators collections."""
        field1 = StringField(required=True)
        field2 = StringField(required=True)
        self.assertIsNot(field1.validators, field2.validators)

    # M2: CSS class joining must be space-separated
    def test_render_css_classes_are_space_separated(self):
        """CSS classes from field init and render() must be space-separated."""
        field = StringField(css_classes='form-control')
        rendered = field.render(name='test_field', css_classes='extra')
        self.assertIn('form-control extra', rendered)
        self.assertNotIn('form-control,extra', rendered)

    # N1: Placeholder must be quoted in rendered HTML
    def test_placeholder_is_quoted_in_rendered_html(self):
        """The placeholder attribute must be enclosed in double quotes."""
        field = StringField(placeholder='Enter your name')
        rendered = field.render(name='test_field')
        self.assertIn('placeholder="Enter your name"', rendered)

    # N3: TextAreaField dimensions must be configurable
    def test_textarea_default_dimensions_present(self):
        """TextAreaField must render with default rows and cols attributes."""
        field = TextAreaField()
        rendered = field.render(name='bio')
        self.assertIn('rows=', rendered)
        self.assertIn('cols=', rendered)

    def test_textarea_configurable_dimensions(self):
        """TextAreaField must honour custom rows and cols passed at init."""
        field = TextAreaField(rows=5, cols=40)
        rendered = field.render(name='bio')
        self.assertIn('rows="5"', rendered)
        self.assertIn('cols="40"', rendered)
