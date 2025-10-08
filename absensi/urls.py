# absensi/urls.py

from django.urls import path
from . import views

urlpatterns = [
    path('', views.daftar_absensi, name='daftar_absensi'),
    path('tambah/', views.tambah_absensi, name='tambah_absensi'),
    # TAMBAHKAN BARIS DI BAWAH INI
    path('hapus/<int:id>/', views.hapus_absensi, name='hapus_absensi'),
]