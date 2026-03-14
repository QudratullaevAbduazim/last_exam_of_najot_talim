import random
import string
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from datetime import timedelta
from django.core.mail import send_mail
from django.conf import settings

from .models import User
from .forms import (
    RegisterForm, LoginForm,
    ForgotPasswordForm, ForgotPasswordPhoneForm,
    ResetPasswordForm, ProfileEditForm,
)


def _gen_code():
    return ''.join(random.choices(string.digits, k=6))


def register_view(request):
    if request.user.is_authenticated:
        return redirect('projects:list')
    form = RegisterForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = form.save()
        login(request, user)
        messages.success(request, f"Xush kelibsiz, {user.username}! 🎉")
        return redirect('projects:list')
    return render(request, 'auth/register.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('projects:list')
    form = LoginForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = form.cleaned_data['user']
        if not form.cleaned_data.get('remember_me'):
            request.session.set_expiry(0)
        login(request, user)
        messages.success(request, f"Xush kelibsiz, {user.username}!")
        return redirect(request.GET.get('next', '/'))
    return render(request, 'auth/login.html', {'form': form})


def logout_view(request):
    logout(request)
    messages.info(request, 'Tizimdan chiqdingiz.')
    return redirect('users:login')


def forgot_password_view(request):
    if request.method == 'POST':
        form = ForgotPasswordForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            user  = User.objects.get(email=email)
            code  = _gen_code()
            user.reset_code         = code
            user.reset_code_expires = timezone.now() + timedelta(minutes=15)
            user.save()

            send_mail(
                subject='Parolni tiklash kodi',
                message=f"Salom {user.username}!\n\nKodingiz: {code}\n\n15 daqiqa amal qiladi.",
                from_email='noreply@freelancemarket.uz',
                recipient_list=[email],
                fail_silently=True,
            )
            print(f"\n{'='*50}\nEMAIL RESET CODE: {code}\nUser: {user.username}\n{'='*50}\n")
            messages.success(request, f"Kod {email} ga yuborildi! (Terminal/Consoleda ham ko'rinadi)")
            request.session['reset_email']  = email
            request.session['reset_method'] = 'email'
            return redirect('users:reset_password')
    else:
        form = ForgotPasswordForm()
    return render(request, 'auth/forgot_password.html', {'form': form, 'method': 'email'})


def forgot_password_phone_view(request):
    if request.method == 'POST':
        form = ForgotPasswordPhoneForm(request.POST)
        if form.is_valid():
            phone = form.cleaned_data['phone']
            user  = User.objects.get(phone=phone)
            code  = _gen_code()
            user.reset_code         = code
            user.reset_code_expires = timezone.now() + timedelta(minutes=15)
            user.save()

            print(f"\n{'='*60}")
            print(f"  SMS SIMULATION => TELEFON: {phone}")
            print(f"  FreelanceMarket: Parolni tiklash kodi: {code}")
            print(f"  Foydalanuvchi: {user.username}")
            print(f"{'='*60}\n")

            messages.success(request, f"📱 Kod terminalda chiqdi! ({phone})")
            request.session['reset_phone']  = phone
            request.session['reset_method'] = 'phone'
            return redirect('users:reset_password')
    else:
        form = ForgotPasswordPhoneForm()
    return render(request, 'auth/forgot_password.html', {'form': form, 'method': 'phone'})


def reset_password_view(request):
    email  = request.session.get('reset_email')
    phone  = request.session.get('reset_phone')
    method = request.session.get('reset_method', 'email')

    if not email and not phone:
        messages.error(request, 'Sessiya tugadi. Qaytadan urinib ko\'ring.')
        return redirect('users:forgot_password')

    if request.method == 'POST':
        form = ResetPasswordForm(request.POST)
        if form.is_valid():
            code = form.cleaned_data['code']
            new_pass = form.cleaned_data['new_password']
            try:
                user = User.objects.get(email=email) if email else User.objects.get(phone=phone)
                if user.reset_code != code:
                    form.add_error('code', "Noto'g'ri kod!")
                elif user.reset_code_expires < timezone.now():
                    form.add_error('code', 'Kod muddati tugagan.')
                else:
                    user.set_password(new_pass)
                    user.reset_code  = None
                    user.reset_code_expires = None
                    user.save()
                    for k in ['reset_email', 'reset_phone', 'reset_method']:
                        request.session.pop(k, None)
                    messages.success(request, 'Parol muvaffaqiyatli o\'zgartirildi! 🎉')
                    return redirect('users:login')
            except User.DoesNotExist:
                messages.error(request, 'Foydalanuvchi topilmadi.')
    else:
        form = ResetPasswordForm()

    return render(request, 'auth/reset_password.html', {
        'form': form, 'method': method, 'contact': email or phone,
    })


@login_required
def profile_view(request, username=None):
    profile_user = get_object_or_404(User, username=username) if username else request.user
    from apps.projects.models import Project
    from apps.bids.models import Bid
    from apps.reviews.models import Review

    ctx = {'profile_user': profile_user}
    if profile_user.is_client():
        ctx['projects'] = Project.objects.filter(client=profile_user).order_by('-created_at')[:5]
        ctx['total_projects'] = Project.objects.filter(client=profile_user).count()
        ctx['completed_projects'] = Project.objects.filter(client=profile_user, status='completed').count()
    else:
        ctx['bids'] = Bid.objects.filter(freelancer=profile_user).order_by('-created_at')[:5]
        ctx['total_bids'] = Bid.objects.filter(freelancer=profile_user).count()
        ctx['won_bids'] = Bid.objects.filter(freelancer=profile_user, status='accepted').count()
        ctx['reviews'] = Review.objects.filter(contract__freelancer=profile_user).order_by('-created_at')
        avg = sum(r.rating for r in ctx['reviews']) / len(ctx['reviews']) if ctx['reviews'] else 0
        ctx['avg_rating'] = round(avg, 1)
    return render(request, 'auth/profile.html', ctx)


@login_required
def profile_edit_view(request):
    form = ProfileEditForm(request.POST or None, request.FILES or None, instance=request.user)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Profil yangilandi!')
        return redirect('users:profile')
    return render(request, 'auth/profile_edit.html', {'form': form})


@login_required
def change_password_view(request):
    if request.method == 'POST':
        old_password = request.POST.get('old_password', '')
        new_password = request.POST.get('new_password', '')
        confirm_password = request.POST.get('confirm_password', '')
        errors = {}

        if not request.user.check_password(old_password):
            errors['old_password'] = "Joriy parol noto'g'ri!"
        if len(new_password) < 6:
            errors['new_password'] = "Parol kamida 6 ta belgi bo'lishi kerak!"
        if new_password != confirm_password:
            errors['confirm_password'] = "Parollar mos kelmadi!"
        if old_password and new_password and old_password == new_password:
            errors['new_password'] = "Yangi parol eski paroldan farq qilishi kerak!"

        if not errors:
            request.user.set_password(new_password)
            request.user.save()
            from django.contrib.auth import update_session_auth_hash
            update_session_auth_hash(request, request.user)
            messages.success(request, '✅ Parol muvaffaqiyatli o\'zgartirildi!')
            return redirect('users:profile')

        return render(request, 'auth/change_password.html', {'errors': errors})

    return render(request, 'auth/change_password.html', {})
