from django import forms 
from django.core.validators import RegexValidator
from .models import User, Application

login_v = RegexValidator(r'^[a-zA-Z0-9]{6,}$', 'Только латиница и цифры не менее 6 символов')
password_v = RegexValidator(r'^.{8,}$', 'Не менее 8 символов')
full_name_v = RegexValidator(r'^[а-яА-ЯёЁ\s]+$', 'Только кириллица')
phone_v = RegexValidator(r'^\+7\(\d{3}\)\d{3}-\d{2}-\d{2}$', '+7(ХХХ)ХХХ-ХХ-ХХ')

def field(cls, label, placeholder, widget_cls=None, **kw):
    widget_cls = widget_cls or cls.widget 
    return cls(label=label, widget=widget_cls(attrs={'placeholder': placeholder}), **kw)

class RegisterForm(forms.ModelForm):
    login = field(forms.CharField, 'Логин', 'Только латиница и цифры не менее 6 символов', validators=[login_v])
    password = field(forms.CharField, 'Пароль', 'Не менее 8 символов', widget_cls=forms.PasswordInput, validators=[password_v])
    full_name = field(forms.CharField, 'ФИО', 'Только кириллица', validators=[full_name_v])
    phone = field(forms.CharField, 'Телефон', '+7(ХХХ)ХХХ-ХХ-ХХ', validators=[phone_v])
    email = field(forms.CharField, 'Почта', 'Введите почту')
    class Meta:
        model = User
        fields = ['login', 'password', 'full_name', 'phone', 'email']
    def _unique(self, field, msg):
        if User.objects.filter(**{field: self.cleaned_data[field]}).exists():
            raise forms.ValidationError(msg)
    def clean_login(self):
        self._unique('login', 'Пользователь с таким логином уже существует')
        return self.cleaned_data['login']
    def clean_email(self):
        self._unique('email', 'Пользователь с такой почтой уже существует')
        return self.cleaned_data['email']

class LoginForm(forms.Form):
    login = field(forms.CharField, 'Логин', 'Только латиница и цифры не менее 6 символов')
    password = field(forms.CharField, 'Пароль', 'Не менее 8 символов', widget_cls=forms.PasswordInput)

class AppForm(forms.ModelForm):
    course_name = field(forms.CharField, 'Название курса', 'Введите название')
    start_date = forms.DateField(label='Желаемая дата начала', widget=forms.DateInput(attrs={'type': 'date'}))
    payment = forms.ChoiceField(label='Способ оплаты', choices=Application.Payment.choices, widget=forms.Select)
    class Meta:
        model = Application
        fields = ['course_name', 'start_date', 'payment']