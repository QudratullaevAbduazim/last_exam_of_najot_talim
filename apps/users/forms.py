from django import forms
from django.contrib.auth import authenticate
from .models import User


class RegisterForm(forms.ModelForm):
    password  = forms.CharField(widget=forms.PasswordInput(attrs={'class': 'form-input', 'placeholder': 'Parol'}))
    password2 = forms.CharField(widget=forms.PasswordInput(attrs={'class': 'form-input', 'placeholder': 'Parolni tasdiqlang'}), label='Tasdiqlash')

    class Meta:
        model  = User
        fields = ['username', 'email', 'phone', 'role', 'bio']
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Foydalanuvchi nomi'}),
            'email':    forms.EmailInput(attrs={'class': 'form-input', 'placeholder': 'Email'}),
            'phone':    forms.TextInput(attrs={'class': 'form-input', 'placeholder': '+998901234567'}),
            'role':     forms.Select(attrs={'class': 'form-input'}),
            'bio':      forms.Textarea(attrs={'class': 'form-input', 'rows': 3, 'placeholder': "O'zingiz haqida..."}),
        }
        labels = {
            'username': 'Foydalanuvchi nomi',
            'email': 'Email',
            'phone': 'Telefon',
            'role': 'Rol',
            'bio': 'Bio',
        }

    def clean(self):
        cd = super().clean()
        if cd.get('password') != cd.get('password2'):
            raise forms.ValidationError('Parollar mos kelmadi!')
        return cd

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data['password'])
        if commit:
            user.save()
        return user


class LoginForm(forms.Form):
    identifier = forms.CharField(
        widget=forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Username, email yoki telefon', 'autofocus': True}),
        label='Username / Email / Telefon'
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={'class': 'form-input', 'placeholder': 'Parol'}),
        label='Parol'
    )
    remember_me = forms.BooleanField(required=False, label='Meni eslab qol')

    def clean(self):
        cd         = super().clean()
        identifier = cd.get('identifier', '').strip()
        password   = cd.get('password', '')

        if not identifier or not password:
            return cd

        user = None
        if '@' in identifier:
            try:
                u    = User.objects.get(email=identifier)
                user = authenticate(username=u.username, password=password)
            except User.DoesNotExist:
                pass
        elif identifier.startswith('+') or identifier.replace(' ', '').isdigit():
            try:
                u    = User.objects.get(phone=identifier)
                user = authenticate(username=u.username, password=password)
            except User.DoesNotExist:
                pass
        else:
            user = authenticate(username=identifier, password=password)

        if user is None:
            raise forms.ValidationError("Login yoki parol noto'g'ri!")
        if not user.is_active:
            raise forms.ValidationError('Akkaunt bloklangan!')

        cd['user'] = user
        return cd


class ForgotPasswordForm(forms.Form):
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={'class': 'form-input', 'placeholder': 'Email manzilingiz'}),
        label='Email'
    )

    def clean_email(self):
        email = self.cleaned_data['email']
        if not User.objects.filter(email=email).exists():
            raise forms.ValidationError("Bu email bilan ro'yxatdan o'tilmagan!")
        return email


class ForgotPasswordPhoneForm(forms.Form):
    phone = forms.CharField(
        widget=forms.TextInput(attrs={'class': 'form-input', 'placeholder': '+998901234567'}),
        label='Telefon raqam'
    )

    def clean_phone(self):
        phone = self.cleaned_data['phone']
        if not User.objects.filter(phone=phone).exists():
            raise forms.ValidationError("Bu telefon bilan ro'yxatdan o'tilmagan!")
        return phone


class ResetPasswordForm(forms.Form):
    code = forms.CharField(
        max_length=6,
        widget=forms.TextInput(attrs={'class': 'form-input otp-input', 'placeholder': '• • • • • •', 'maxlength': '6', 'inputmode': 'numeric'}),
        label='Tasdiqlash kodi'
    )
    new_password = forms.CharField(
        widget=forms.PasswordInput(attrs={'class': 'form-input', 'placeholder': 'Yangi parol'}),
        label='Yangi parol'
    )
    confirm_password = forms.CharField(
        widget=forms.PasswordInput(attrs={'class': 'form-input', 'placeholder': 'Parolni tasdiqlang'}),
        label='Tasdiqlang'
    )

    def clean(self):
        cd = super().clean()
        if cd.get('new_password') != cd.get('confirm_password'):
            raise forms.ValidationError('Parollar mos kelmadi!')
        return cd


class ProfileEditForm(forms.ModelForm):
    class Meta:
        model  = User
        fields = ['username', 'email', 'phone', 'bio', 'avatar']
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-input'}),
            'email':    forms.EmailInput(attrs={'class': 'form-input'}),
            'phone':    forms.TextInput(attrs={'class': 'form-input'}),
            'bio':      forms.Textarea(attrs={'class': 'form-input', 'rows': 4}),
            'avatar':   forms.FileInput(attrs={'class': 'form-input'}),
        }
