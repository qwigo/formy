from typing import Any, Dict, List, Optional

from valley.properties import (
    BaseProperty as VBaseProperty,
    BooleanProperty,
    DateProperty,
    DateTimeProperty,
    EmailProperty,
    FloatProperty,
    IntegerProperty,
    SlugProperty,
    StringProperty,
)

from formy.utils import temp_env


class BaseField(VBaseProperty):
    template: str = 'formy/fields/base.html'
    static_assets: tuple = tuple()
    css_classes: str = ''
    value: Any = None
    name: Optional[str] = None
    input_type: str = 'text'

    def __init__(
            self,
            default_value: Any = None,
            required: bool = False,
            validators: Optional[List] = None,
            verbose_name: Optional[str] = None,
            css_classes: Optional[str] = None,
            placeholder: Optional[str] = None,
            help_text: Optional[str] = None,
            static_assets: Optional[tuple] = None,
            template: Optional[str] = None,
            **kwargs: Any,
    ) -> None:
        super().__init__(
            default_value=default_value,
            required=required,
            validators=validators,
            **kwargs,
        )
        self.template = template or self.template
        self.static_assets = static_assets or self.static_assets
        self.css_classes = css_classes or self.css_classes
        self.verbose_name = verbose_name
        self.placeholder = placeholder or self.verbose_name
        self.help_text = help_text

    def get_verbose_name(self) -> str:
        if self.verbose_name:
            return self.verbose_name
        if self.name:
            return self.name.replace('_', ' ').title()
        return ''

    def render(
            self,
            name: Optional[str] = None,
            value: Any = None,
            css_classes: Optional[str] = None,
            input_type: Optional[str] = None,
            placeholder: Optional[str] = None,
            choices: Optional[Dict] = None,
            errors: Optional[Dict] = None,
    ) -> str:
        if errors is None:
            errors = {}
        name = name or self.name
        verbose_name = self.verbose_name or (name.replace('_', ' ').title() if name else '')
        value = value or self.value
        choices = choices or self.choices
        input_type = input_type or self.input_type
        placeholder = placeholder or self.placeholder or verbose_name
        error = errors.get(name)
        if css_classes and self.css_classes:
            css_classes = '{} {}'.format(self.css_classes, css_classes)
        elif not css_classes:
            css_classes = self.css_classes

        return temp_env.get_template(self.template).render(
            name=name,
            error=error,
            choices=choices,
            value=value,
            verbose_name=verbose_name,
            placeholder=placeholder,
            css_classes=css_classes,
            input_type=input_type,
        )


class StringField(StringProperty, BaseField):
    pass


class SlugField(SlugProperty, BaseField):
    pass


class EmailField(EmailProperty, BaseField):
    input_type = 'email'


class IntegerField(IntegerProperty, BaseField):
    input_type = 'number'


class PasswordField(StringField):
    input_type = 'password'


class FloatField(FloatProperty, BaseField):
    input_type = 'number'


class BooleanField(BooleanProperty, BaseField):
    input_type = 'checkbox'


class DateField(DateProperty, BaseField):
    input_type = 'date'

    def __init__(
            self,
            default_value: Any = None,
            required: bool = True,
            validators: Optional[List] = None,
            verbose_name: Optional[str] = None,
            auto_now: bool = False,
            auto_now_add: bool = False,
            **kwargs: Any,
    ) -> None:
        super().__init__(
            default_value=default_value,
            required=required,
            validators=validators,
            verbose_name=verbose_name,
            **kwargs,
        )
        self.auto_now = auto_now
        self.auto_now_add = auto_now_add


class DateTimeField(DateTimeProperty, BaseField):
    input_type = 'datetime-local'

    def __init__(
            self,
            default_value: Any = None,
            required: bool = True,
            validators: Optional[List] = None,
            verbose_name: Optional[str] = None,
            auto_now: bool = False,
            auto_now_add: bool = False,
            **kwargs: Any,
    ) -> None:
        super().__init__(
            default_value=default_value,
            required=required,
            validators=validators,
            verbose_name=verbose_name,
            **kwargs,
        )
        self.auto_now = auto_now
        self.auto_now_add = auto_now_add


class ChoiceField(BaseField):
    template = 'formy/fields/select.html'


class MultipleChoiceField(BaseField):
    template = 'formy/fields/select-multiple.html'


class TextAreaField(BaseField):
    template = 'formy/fields/textarea.html'
    rows: int = 10
    cols: int = 30

    def __init__(
            self,
            default_value: Any = None,
            required: bool = False,
            validators: Optional[List] = None,
            verbose_name: Optional[str] = None,
            css_classes: Optional[str] = None,
            placeholder: Optional[str] = None,
            help_text: Optional[str] = None,
            static_assets: Optional[tuple] = None,
            template: Optional[str] = None,
            rows: int = 10,
            cols: int = 30,
            **kwargs: Any,
    ) -> None:
        super().__init__(
            default_value=default_value,
            required=required,
            validators=validators,
            verbose_name=verbose_name,
            css_classes=css_classes,
            placeholder=placeholder,
            help_text=help_text,
            static_assets=static_assets,
            template=template,
            **kwargs,
        )
        self.rows = rows
        self.cols = cols

    def render(
            self,
            name: Optional[str] = None,
            value: Any = None,
            css_classes: Optional[str] = None,
            input_type: Optional[str] = None,
            placeholder: Optional[str] = None,
            choices: Optional[Dict] = None,
            errors: Optional[Dict] = None,
    ) -> str:
        if errors is None:
            errors = {}
        name = name or self.name
        verbose_name = self.verbose_name or (name.replace('_', ' ').title() if name else '')
        value = value or self.value
        input_type = input_type or self.input_type
        placeholder = placeholder or self.placeholder or verbose_name
        error = errors.get(name)
        if css_classes and self.css_classes:
            css_classes = '{} {}'.format(self.css_classes, css_classes)
        elif not css_classes:
            css_classes = self.css_classes

        return temp_env.get_template(self.template).render(
            name=name,
            error=error,
            value=value,
            verbose_name=verbose_name,
            placeholder=placeholder,
            css_classes=css_classes,
            input_type=input_type,
            rows=self.rows,
            cols=self.cols,
        )


class CKEditor(BaseField):
    template = 'formy/fields/ckeditor.html'
    static_assets = (
        '<script src="https://cdn.ckeditor.com/4.22.1/standard/ckeditor.js"'
        ' crossorigin="anonymous"></script>',
    )
