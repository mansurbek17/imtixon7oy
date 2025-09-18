from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm, PasswordChangeForm
from django.contrib.auth import get_user_model
from .models import (
    FoydalanuvchiProfil, UmumiyMalumot, Talim, Tajriba,
    Statistika, PortfolioCategory, PortfolioItem, ContactInfo
)

User = get_user_model()

class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ["username", "first_name", "last_name", "email", "password1", "password2"]
    


# Login formasi
class LoginForm(AuthenticationForm):
    username = forms.CharField(label="Foydalanuvchi nomi")
    password = forms.CharField(label="Parol", widget=forms.PasswordInput)


# Profilni yangilash formasi
class ProfilForm(forms.ModelForm):
    class Meta:
        model = FoydalanuvchiProfil
        fields = ['bio', 'rasm', 'tugilgan_sana', 'shahar', 'yosh', 'website', 'telefon', 'level', 'email', 'freelance',
                  'facebook', 'instagram', 'telegram', 'github']
# 🔹 Parolni o‘zgartirish formasi
class CustomPasswordChangeForm(PasswordChangeForm):
    old_password = forms.CharField(
        widget=forms.PasswordInput(attrs={'class': 'form-control'})
    )
    new_password1 = forms.CharField(
        widget=forms.PasswordInput(attrs={'class': 'form-control'})
    )
    new_password2 = forms.CharField(
        widget=forms.PasswordInput(attrs={'class': 'form-control'})
    )

# 🔹 Foydalanuvchi profil formasi
class FoydalanuvchiProfilForm(forms.ModelForm):
    class Meta:
        model = FoydalanuvchiProfil
        fields = [
            'bio', 'rasm', 'tugilgan_sana', 'shahar', 'yosh',
            'website', 'telefon', 'level', 'email', 'freelance',
            'facebook', 'instagram', 'telegram', 'github'
        ]

# 🔹 Umumiy ma’lumot formasi
class UmumiyMalumotForm(forms.ModelForm):
    class Meta:
        model = UmumiyMalumot
        fields = ['toliq_ism', 'tavsif', 'manzil', 'telefon', 'email']

# 🔹 Ta’lim formasi
class TalimForm(forms.ModelForm):
    class Meta:
        model = Talim
        fields = ['daraja', 'boshlanish_yili', 'tugash_yili', 'muassasa', 'tavsif']

# 🔹 Ish tajribasi formasi
class TajribaForm(forms.ModelForm):
    class Meta:
        model = Tajriba
        fields = ['lavozim', 'boshlanish_yili', 'tugash_yili', 'kompaniya', 'tavsif']

# 🔹 Statistika formasi
class StatistikaForm(forms.ModelForm):
    class Meta:
        model = Statistika
        fields = ['nomi', 'qiymat', 'tavsif', 'icon']

# 🔹 Portfolio kategoriya formasi
class PortfolioCategoryForm(forms.ModelForm):
    class Meta:
        model = PortfolioCategory
        fields = ['name', 'slug']

# 🔹 Portfolio item formasi
class PortfolioItemForm(forms.ModelForm):
    class Meta:
        model = PortfolioItem
        fields = ['title', 'description', 'image', 'category', 'gallery_name']

# 🔹 Contact formasi
class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactInfo
        fields = ['address', 'phone', 'email', 'map_embed_url']
