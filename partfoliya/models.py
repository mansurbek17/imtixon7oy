from django.db import models
from django.contrib.auth import get_user_model

user = get_user_model()







class FoydalanuvchiProfil(models.Model):
    foydalanuvchi = models.OneToOneField(user, on_delete=models.CASCADE)
    ism = models.CharField(max_length=150)   # 🔹 qo‘shildi
    bio = models.TextField(blank=True, null=True)
    bioo = models.TextField(blank=True, null=True)
    rasm = models.ImageField(upload_to='avatars/', blank=True, null=True)
    tugilgan_sana = models.DateField(blank=True, null=True)
    shahar = models.CharField(max_length=255, blank=True, null=True)
    yosh = models.IntegerField(blank=True, null=True)
    website = models.URLField(blank=True, null=True)
    telefon = models.CharField(max_length=15, blank=True, null=True)
    level = models.CharField(max_length=50, blank=True, null=True)
    email = models.EmailField(blank=True, null=True)
    freelance = models.CharField(max_length=50, blank=True, null=True)
    
    # Social linklar
    facebook = models.URLField(blank=True, null=True)
    instagram = models.URLField(blank=True, null=True)
    telegram = models.URLField(blank=True, null=True)
    github = models.URLField(blank=True, null=True)

    def __str__(self):
        return self.foydalanuvchi.username
    

# Umumiy ma'lumotlar (Summary)
class UmumiyMalumot(models.Model):
    foydalanuvchi = models.OneToOneField(user, on_delete=models.CASCADE)
    toliq_ism = models.CharField(max_length=150, verbose_name="To‘liq ism")
    tavsif = models.TextField(verbose_name="Tavsif")
    manzil = models.CharField(max_length=200, verbose_name="Manzil")
    telefon = models.CharField(max_length=50, verbose_name="Telefon")
    email = models.EmailField(verbose_name="Email")

    def __str__(self):
        return self.toliq_ism
    
class Resume(models.Model):
    description = models.TextField()
    
    def __str__(self):
        return self.description[:250] 

# Ta'lim (Education)
class Talim(models.Model):
    foydalanuvchi = models.ForeignKey(user, on_delete=models.CASCADE)
    daraja = models.CharField(max_length=200, verbose_name="Daraja (masalan: Magistr)")
    boshlanish_yili = models.CharField(max_length=10, verbose_name="Boshlanish yili")
    tugash_yili = models.CharField(max_length=10, blank=True, null=True, verbose_name="Tugash yili")
    muassasa = models.CharField(max_length=200, verbose_name="O‘quv muassasa")
    tavsif = models.TextField(blank=True, verbose_name="Qo‘shimcha tavsif")

    def __str__(self):
        return f"{self.daraja} ({self.boshlanish_yili}-{self.tugash_yili})"


# Ish tajribasi (Experience)
class Tajriba(models.Model):
    foydalanuvchi = models.ForeignKey(user, on_delete=models.CASCADE)
    lavozim = models.CharField(max_length=200, verbose_name="Lavozim")
    boshlanish_yili = models.CharField(max_length=10, verbose_name="Boshlanish yili")
    tugash_yili = models.CharField(max_length=10, blank=True, null=True, verbose_name="Tugash yili")
    kompaniya = models.CharField(max_length=200, verbose_name="Kompaniya")
    tavsif = models.TextField(blank=True, verbose_name="Tavsif")

    def __str__(self):
        return f"{self.lavozim} ({self.kompaniya})"





class Statistika(models.Model):
    nomi = models.CharField(max_length=255)  # Baxtli mijozlar, Loyihalar, ...
    qiymat = models.PositiveIntegerField(default=0)  # Masalan: 10, 25, 1453, 32
    tavsif = models.TextField(blank=True, null=True)  # Qisqa izoh
    icon = models.CharField(max_length=100, blank=True, null=True)  # Bi icon class: bi-emoji-smile

    def __str__(self):
        return self.nomi

class PortfolioCategory(models.Model):
    name = models.CharField(max_length=50)
    slug = models.SlugField(unique=True)

    def __str__(self):
        return self.name

class PortfolioItem(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to='portfolio/')
    category = models.ForeignKey(PortfolioCategory, on_delete=models.CASCADE, related_name='items')
    gallery_name = models.CharField(max_length=50, blank=True, help_text="Glightbox gallery name")

    def __str__(self):
        return self.title   

#contact message modeli
class ContactInfo(models.Model):
    address = models.CharField(max_length=255)
    phone = models.CharField(max_length=50)
    email = models.EmailField()
    map_embed_url = models.TextField(blank=True, null=True)  # Google Maps iframe src

    def __str__(self):
        return "Contact Info"
    


class PortfolioSection(models.Model):
    title = models.CharField(max_length=100, default="Portfolio")
    description = models.TextField(blank=True)

    def __str__(self):
        return self.title

class Skill(models.Model):
    name = models.CharField(max_length=50)
    percentage = models.PositiveIntegerField(default=0)  # foiz 0-100
    order = models.PositiveIntegerField(default=0)      # qaysi tartibda chiqishi kerak

    def __str__(self):
        return f"{self.name} - {self.percentage}%"




