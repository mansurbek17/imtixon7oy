from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout , authenticate 
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import update_session_auth_hash
from .forms import*
from .models import*
import io, os
from django.http import HttpResponse
from django.template.loader import render_to_string
from django.conf import settings
from xhtml2pdf import pisa
from .models import FoydalanuvchiProfil
from django.contrib.auth import get_user_model


# ----------------- AUTH -----------------

def index(request):
    foydalanuvchiProfil = FoydalanuvchiProfil.objects.first()   # yoki kerakli filter
    umumiyMalumot = UmumiyMalumot.objects.first()
    talimlar = Talim.objects.all()
    tajribalar = Tajriba.objects.all()
    resume = Resume.objects.first()
    contactInfo = ContactInfo.objects.first()
    portfolio_categories  = PortfolioCategory.objects.all()
    portfolio_items  = PortfolioItem.objects.all()
    portfoliosection  = PortfolioSection.objects.first()  # birinchi yozuvni olamiz
    skills = Skill.objects.all().order_by('order')  # level bo‘yicha kamayish tartibida

    

    context = {
        "FoydalanuvchiProfil": foydalanuvchiProfil,
        "UmumiyMalumot": umumiyMalumot,
        "talimlar": talimlar,
        "tajribalar": tajribalar,
        "resume": resume,
        "contactInfo": contactInfo,
        "PortfolioCategory": portfolio_categories ,
        "PortfolioItem": portfolio_items ,
        "PortfolioSection": portfoliosection ,
        "skills": skills,
        

    }

    
    return render(request, "index.html",context)

def register_view(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            # Profil yaratamiz
            FoydalanuvchiProfil.objects.create(
                foydalanuvchi=user,
                ism=user.first_name or user.username
            )
            login(request, user)
            messages.success(request, "Hisob muvaffaqiyatli yaratildi ✅")
            return redirect("profile")
        else:
            messages.error(request, "Xatolik yuz berdi, ma’lumotlarni tekshiring ❌")
    else:
        form = RegisterForm()
    return render(request, "register.html", {"form": form})

# Login
def login_view(request):
    if request.method == "POST":
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, "Xush kelibsiz 😊")
            return redirect("profile")
        else:
            messages.error(request, "Login yoki parol xato ❌")
    else:
        form = LoginForm()
    return render(request, "addlogin.html", {"form": form})

# Logout
def logout_view(request):
    logout(request)
    messages.info(request, "Siz tizimdan chiqdingiz 👋")
    return redirect("login")

# Profilni ko‘rish
@login_required
def profile_view(request):
    profil = FoydalanuvchiProfil.objects.filter(foydalanuvchi=request.user).first()
    return render(request, "addlogin.html", {"profil": profil})


# Profilni tahrirlash
@login_required
def edit_profile_view(request):
    profil = FoydalanuvchiProfil.objects.filter(foydalanuvchi=request.user).first()
    if request.method == "POST":
        form = ProfilForm(request.POST, request.FILES, instance=profil)
        if form.is_valid():
            form.save()
            return redirect("profile")
    else:
        form = ProfilForm(instance=profil)
    return render(request, "profil_update.html", {"form": form})
# 🔹 Parolni o‘zgartirish
@login_required
def change_password_view(request):
    if request.method == "POST":
        form = CustomPasswordChangeForm(request.user, request.POST)
        if form.is_valid():
            user = form.save()
            update_session_auth_hash(request, user)  # avtomatik login qoldiradi
            messages.success(request, "Parol muvaffaqiyatli yangilandi!")
            return redirect("profile")
    else:
        form = CustomPasswordChangeForm(request.user)
    return render(request, "password_change.html", {"form": form})

@login_required
def ProfilView(request):
    profil, created = FoydalanuvchiProfil.objects.get_or_create(foydalanuvchi=request.user)
    if request.method == "POST":
        form = FoydalanuvchiProfilForm(request.POST, request.FILES, instance=profil)
        if form.is_valid():
            form.save()
            messages.success(request, "Profil yangilandi!")
            return redirect("profile_view")
    else:
        form = FoydalanuvchiProfilForm(instance=profil)
    return render(request, "profil_form.html", {"form": form})





# ----------------- UMUMIY MALUMOT -----------------

@login_required
def UmumiyMalumotCreate(request):
    if request.method == "POST":
        UmumiyMalumotForm = UmumiyMalumotForm(request.POST)
        if UmumiyMalumotForm.is_valid():
            UmumiyMalumot = UmumiyMalumotForm.save(commit=False)
            UmumiyMalumot.foydalanuvchi = request.user
            UmumiyMalumot.save()
            messages.success(request, "Umumiy ma’lumot qo‘shildi!")
            return redirect("index")
    else:
        UmumiyMalumotForm = UmumiyMalumotForm()
    return render(request, "index.html", {"UmumiyMalumotForm": UmumiyMalumotForm})


@login_required
def UmumiyMalumotUpdate(request, pk):
    umumiy = get_object_or_404(UmumiyMalumot, pk=pk, foydalanuvchi=request.user)
    if request.method == "POST":
        UmumiyMalumotForm = UmumiyMalumotForm(request.POST, instance=umumiy)
        if UmumiyMalumotForm.is_valid():
            UmumiyMalumotForm.save()
            messages.success(request, "Umumiy ma’lumot yangilandi!")
            return redirect("index")
    else:
        UmumiyMalumotForm = UmumiyMalumotForm(instance=umumiy)
    return render(request, "resume/umumiy_form.html", {"form": UmumiyMalumotForm})


# ----------------- TA’LIM CRUD -----------------

@login_required
def TalimCreate(request):
    if request.method == "POST":
        form = TalimForm(request.POST)
        if form.is_valid():
            talim = form.save(commit=False)
            talim.foydalanuvchi = request.user
            talim.save()
            return redirect("index")
    else:
        form = TalimForm()
    return render(request, "resume/talim_form.html", {"form": form})


@login_required
def TalimUpdate(request, pk):
    talim = get_object_or_404(Talim, pk=pk, foydalanuvchi=request.user)
    if request.method == "POST":
        form = TalimForm(request.POST, instance=talim)
        if form.is_valid():
            form.save()
            return redirect("index")
    else:
        form = TalimForm(instance=talim)
    return render(request, "resume/talim_form.html", {"form": form})


@login_required
def TalimDelete(request, pk):
    talim = get_object_or_404(Talim, pk=pk, foydalanuvchi=request.user)
    talim.delete()
    return redirect("index")


# ----------------- TAJRIBA CRUD -----------------

@login_required
def TajribaCreate(request):
    if request.method == "POST":
        form = TajribaForm(request.POST)
        if form.is_valid():
            tajriba = form.save(commit=False)
            tajriba.foydalanuvchi = request.user
            tajriba.save()
            return redirect("index")
    else:
        form = TajribaForm()
    return render(request, "resume/tajriba_form.html", {"form": form})


@login_required
def TajribaUpdate(request, pk):
    tajriba = get_object_or_404(Tajriba, pk=pk, foydalanuvchi=request.user)
    if request.method == "POST":
        form = TajribaForm(request.POST, instance=tajriba)
        if form.is_valid():
            form.save()
            return redirect("index")
    else:
        form = TajribaForm(instance=tajriba)
    return render(request, "resume/tajriba_form.html", {"form": form})


@login_required
def TajribaDelete(request, pk):
    tajriba = get_object_or_404(Tajriba, pk=pk, foydalanuvchi=request.user)
    tajriba.delete()
    return redirect("index")


# ----------------- STATISTIKA -----------------

def StatistikaCreate(request):
    if request.method == "POST":
        form = StatistikaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("index")
    else:
        form = StatistikaForm()
    return render(request, "statistika/statistika_form.html", {"form": form})


# ----------------- PORTFOLIO -----------------

def PortfolioItemCreate(request):
    if request.method == "POST":
        form = PortfolioItemForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("index")
    else:
        form = PortfolioItemForm()
    return render(request, "portfolio/portfolio_form.html", {"form": form})


def PortfolioItemUpdate(request, pk):
    item = get_object_or_404(PortfolioItem, pk=pk)
    if request.method == "POST":
        form = PortfolioItemForm(request.POST, request.FILES, instance=item)
        if form.is_valid():
            form.save()
            return redirect("index")
    else:
        form = PortfolioItemForm(instance=item)
    return render(request, "portfolio/portfolio_form.html", {"form": form})


def PortfolioItemDelete(request, pk):
    item = get_object_or_404(PortfolioItem, pk=pk)
    item.delete()
    return redirect("index")


# ----------------- CONTACT -----------------

def ContactView(request):
    info = ContactInfo.objects.first()
    return render(request, "contact/contact.html", {"info": info})

@login_required
def resume_view(request):
    foydalanuvchi = request.user  # Hozir login bo‘lgan user

    # Umumiy ma'lumot
    umumiy = UmumiyMalumot.objects.filter(foydalanuvchi=foydalanuvchi).first()

    # Ta'lim va tajriba
    talimlar = Talim.objects.filter(foydalanuvchi=foydalanuvchi)
    tajribalar = Tajriba.objects.filter(foydalanuvchi=foydalanuvchi)

    # Profil (agar kerak bo‘lsa)
    profil = FoydalanuvchiProfil.objects.filter(foydalanuvchi=foydalanuvchi).first()

    context = {
        "UmumiyMalumot": umumiy,
        "talimlar": talimlar,
        "tajribalar": tajribalar,
        "profil": profil,
    }
    return render(request, "index.html", context)

def portfolio_detail(request, pk):
    item = get_object_or_404(PortfolioItem, pk=pk)
    return render(request, 'portfolio_detail.html', {'item': item})
from django.http import HttpResponse
from django.template.loader import render_to_string
from xhtml2pdf import pisa
import os, io
from django.conf import settings
from .models import FoydalanuvchiProfil

def download_about_pdf(request):
    # Oxirgi yaratilgan profilni olish
    profil = FoydalanuvchiProfil.objects.first()   # yoki kerakli filter
    if not profil:
        return HttpResponse("❌ Bazada foydalanuvchi profili topilmadi!", status=404)
    print(profil)

    # Rasm path
    image_path = os.path.join(settings.MEDIA_ROOT, str(profil.rasm)) if profil.rasm else None

    context = {
        "username": profil.foydalanuvchi.username,
        "ism": profil.ism,
        "bio": profil.bio,
        "bioo": profil.bioo,
        "birth_date": profil.tugilgan_sana.strftime("%d %B %Y") if profil.tugilgan_sana else "",
        "shahar": profil.shahar,
        "yosh": profil.yosh,
        "website": profil.website,
        "telefon": profil.telefon,
        "level": profil.level,
        "email": profil.email,
        "freelance": profil.freelance,
        "facebook": profil.facebook,
        "instagram": profil.instagram,
        "telegram": profil.telegram,
        "github": profil.github,
        "photo": image_path,
    }

    html = render_to_string("pdf_portfolio.html", context)

    response = HttpResponse(content_type="application/pdf")
    response['Content-Disposition'] = 'attachment; filename="user_profile.pdf"'

    print(html)

    pisa_status = pisa.CreatePDF(io.BytesIO(html.encode("utf-8")), dest=response, encoding="utf-8")
    if pisa_status.err:
        return HttpResponse("❌ PDF yaratishda xato yuz berdi!", status=500)

    return response
