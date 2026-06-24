from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import AuthenticationForm, PasswordResetForm, SetPasswordForm
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError

from .models import Consulta

User = get_user_model()


class ContactoForm(forms.ModelForm):
    class Meta:
        model = Consulta
        fields = ['nombre', 'email', 'asunto', 'mensaje']
        labels = {
            'nombre': 'Nombre',
            'email': 'Correo electrónico',
            'asunto': 'Asunto',
            'mensaje': 'Mensaje',
        }
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Tu nombre'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'tuemail@ejemplo.com'}),
            'asunto': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Motivo de tu consulta'}),
            'mensaje': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Contanos sobre tu proyecto...', 'rows': 6}),
        }

    def clean_nombre(self):
        nombre = self.cleaned_data['nombre'].strip()
        if any(caracter.isdigit() for caracter in nombre):
            raise forms.ValidationError('El nombre no debe contener números.')
        return nombre

    def clean_asunto(self):
        asunto = self.cleaned_data['asunto'].strip()
        if len(asunto) < 4:
            raise forms.ValidationError('El asunto debe tener al menos 4 caracteres.')
        return asunto

    def clean_mensaje(self):
        mensaje = self.cleaned_data['mensaje'].strip()
        if len(mensaje) < 10:
            raise forms.ValidationError('El mensaje debe tener al menos 10 caracteres.')
        return mensaje


class ConsultaPanelForm(forms.ModelForm):
    class Meta:
        model = Consulta
        fields = ['nombre', 'email', 'asunto', 'mensaje']
        labels = {
            'nombre': 'Nombre',
            'email': 'Correo electrónico',
            'asunto': 'Asunto',
            'mensaje': 'Mensaje',
        }
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'asunto': forms.TextInput(attrs={'class': 'form-control'}),
            'mensaje': forms.Textarea(attrs={'class': 'form-control', 'rows': 6}),
        }


class RegistroClienteForm(forms.Form):
    nombre = forms.CharField(label='Nombre', max_length=120, widget=forms.TextInput(attrs={'class': 'form-control'}))
    apellido = forms.CharField(label='Apellido', max_length=120, widget=forms.TextInput(attrs={'class': 'form-control'}))
    email = forms.EmailField(label='Correo electrónico', widget=forms.EmailInput(attrs={'class': 'form-control'}))
    password1 = forms.CharField(label='Contraseña', widget=forms.PasswordInput(attrs={'class': 'form-control'}))
    password2 = forms.CharField(label='Repetir contraseña', widget=forms.PasswordInput(attrs={'class': 'form-control'}))

    def clean_email(self):
        email = self.cleaned_data['email'].lower().strip()
        if User.objects.filter(username=email).exists() or User.objects.filter(email=email).exists():
            raise forms.ValidationError('Ya existe una cuenta registrada con este correo.')
        return email

    def clean(self):
        cleaned_data = super().clean()
        password1 = cleaned_data.get('password1')
        password2 = cleaned_data.get('password2')

        if password1 and password2 and password1 != password2:
            raise forms.ValidationError('Las contraseñas no coinciden.')

        if password1:
            try:
                validate_password(password1)
            except ValidationError as error:
                self.add_error('password1', error)

        return cleaned_data


class ValidacionCuentaForm(forms.Form):
    email = forms.EmailField(label='Correo electrónico', widget=forms.EmailInput(attrs={'class': 'form-control'}))
    codigo_validacion = forms.CharField(label='Código de validación', max_length=20, widget=forms.TextInput(attrs={'class': 'form-control'}))


class EmailLoginForm(AuthenticationForm):
    username = forms.EmailField(label='Correo electrónico', widget=forms.EmailInput(attrs={'class': 'form-control'}))
    password = forms.CharField(label='Contraseña', widget=forms.PasswordInput(attrs={'class': 'form-control'}))


class RecuperarPasswordForm(PasswordResetForm):
    email = forms.EmailField(label='Correo electrónico', widget=forms.EmailInput(attrs={'class': 'form-control'}))


class RestablecerPasswordForm(SetPasswordForm):
    new_password1 = forms.CharField(label='Nueva contraseña', widget=forms.PasswordInput(attrs={'class': 'form-control'}))
    new_password2 = forms.CharField(label='Repetir nueva contraseña', widget=forms.PasswordInput(attrs={'class': 'form-control'}))
