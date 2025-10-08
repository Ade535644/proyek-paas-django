# absensi/views.py

from django.shortcuts import render, redirect, get_object_or_404
from .models import Absensi
from django.contrib import messages # <-- 1. TAMBAHKAN IMPORT INI
from django.utils import timezone
from django.db.models import Count

# ... (fungsi daftar_absensi tidak berubah) ...
def daftar_absensi(request):
    # --- MULAI LOGIKA FILTER ---
    # 1. Ambil daftar unik mata kuliah untuk dropdown filter
    daftar_matkul = Absensi.objects.values_list('mata_kuliah', flat=True).distinct().order_by('mata_kuliah')

    # 2. Ambil semua data absensi sebagai dasar
    semua_absensi = Absensi.objects.all()

    # 3. Cek apakah ada parameter filter di URL (dari form GET)
    matkul_filter = request.GET.get('matkul_filter', '')
    if matkul_filter:
        semua_absensi = semua_absensi.filter(mata_kuliah=matkul_filter)
    
    # Urutkan data setelah difilter
    semua_absensi = semua_absensi.order_by('-waktu_absen')
    # --- SELESAI LOGIKA FILTER ---


    # --- LOGIKA STATISTIK ---
    # Hitung statistik berdasarkan data yang sudah difilter
    total_absensi = semua_absensi.count()
    absensi_hari_ini = semua_absensi.filter(waktu_absen__date=timezone.now().date()).count()

    # Cari mata kuliah terpopuler (ini bisa kita biarkan dari total data, atau dari data terfilter)
    # Untuk kesederhanaan, kita tetap ambil dari total data
    populer = Absensi.objects.values('mata_kuliah').annotate(jumlah=Count('mata_kuliah')).order_by('-jumlah').first()
    matkul_populer = populer['mata_kuliah'] if populer else "-"


    konteks = {
        'semua_absensi': semua_absensi,
        'total_absensi': total_absensi,
        'absensi_hari_ini': absensi_hari_ini,
        'matkul_populer': matkul_populer,
        'daftar_matkul': daftar_matkul, # Kirim daftar matkul ke template
        'matkul_filter_saat_ini': matkul_filter, # Kirim filter yang aktif
    }
    
    return render(request, 'absensi/daftar_absensi.html', konteks)


def tambah_absensi(request):
    if request.method == 'POST':
        nama = request.POST.get('nama_mahasiswa')
        nim = request.POST.get('nim')
        matkul = request.POST.get('mata_kuliah')
        status = request.POST.get('status_kehadiran')

        Absensi.objects.create(
            nama_mahasiswa=nama,
            nim=nim,
            mata_kuliah=matkul,
            status_kehadiran=status
        )
        
        # 2. TAMBAHKAN PESAN SUKSES DI SINI
        messages.success(request, f"Absensi untuk '{nama}' berhasil ditambahkan!")
        
        return redirect('daftar_absensi')

    # ... (sisa fungsi tambah_absensi tidak berubah) ...
    pilihan_matkul = Absensi.PILIHAN_MATKUL
    pilihan_status = Absensi.PILIHAN_STATUS
    konteks = {
        'pilihan_matkul': pilihan_matkul,
        'pilihan_status': pilihan_status,
    }
    return render(request, 'absensi/tambah_absensi.html', konteks)


def hapus_absensi(request, id):
    absensi_untuk_dihapus = get_object_or_404(Absensi, id=id)
    nama_mahasiswa = absensi_untuk_dihapus.nama_mahasiswa # Simpan nama sebelum dihapus
    absensi_untuk_dihapus.delete()
    
    # 3. TAMBAHKAN PESAN SUKSES DI SINI
    messages.success(request, f"Data absensi '{nama_mahasiswa}' berhasil dihapus.")
    
    return redirect('daftar_absensi')