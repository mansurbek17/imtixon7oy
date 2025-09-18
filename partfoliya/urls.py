from django.urls import path
from .views import *
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [ 
    # Asosiy sahifa
    path('', index, name='index'),

    # Foydalanuvchi auth
    path('profile/', ProfilView, name='profile_view'),

    # CV yuklab olish
    # path('cv/<int:user_id>/download/', DownloadCV, name='download_cv'),

    # Parol o‘zgartirish
    path("register/", register_view, name="register"),
    path("login/", login_view, name="login"),
    path("logout/", logout_view, name="logout"),
    path("profile/", profile_view, name="profile"),
    path("profile/edit/", edit_profile_view, name="edit_profile"),
    path("change-password/", change_password_view, name="change_password"),
    path("resume/", index, name="resume"),




    # Statistika CRUD
    path('statistika/create/', StatistikaCreate, name='statistika_create'),

    # Portfolio CRUD
    path('portfolio/create/', PortfolioItemCreate, name='portfolio_create'),
    path('portfolio/<int:pk>/edit/', PortfolioItemUpdate, name='portfolio_update'),
    path('portfolio/<int:pk>/delete/', PortfolioItemDelete, name='portfolio_delete'),
    path('portfolio/<int:pk>/', portfolio_detail, name='portfolio_detail'),  # <-- shu kerak


    # Kontakt sahifa
    path('contact/', ContactView, name='contact'),
    path('download-pdf/', download_about_pdf, name='download_about_pdf'),]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
