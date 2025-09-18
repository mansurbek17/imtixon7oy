from django.contrib import admin
from .models import *

admin.site.register([Talim,  FoydalanuvchiProfil, Statistika, ContactInfo , PortfolioItem, PortfolioCategory, Tajriba, UmumiyMalumot])
admin.site.register(Resume) 
admin.site.register(PortfolioSection)   
admin.site.register(Skill)



# Register your models here.
 