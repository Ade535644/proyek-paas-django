# project_simpelabsen/urls.py

from django.contrib import admin
from django.urls import path, include  # <-- Pastikan ada 'include'

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('absensi.urls')),   # <-- Baris ini yang paling penting
]