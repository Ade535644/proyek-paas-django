# absensi/models.py

from django.db import models

class Absensi(models.Model):
    PILIHAN_MATKUL = [
        ('Cloud Computing', 'Cloud Computing'),
        ('Struktur Data', 'Struktur Data'),
        ('Kecerdasan Buatan', 'Kecerdasan Buatan'),
    ]
    PILIHAN_STATUS = [
        ('Hadir', 'Hadir'),
        ('Izin', 'Izin'),
        ('Sakit', 'Sakit'),
    ]

    nama_mahasiswa = models.CharField(max_length=100)
    nim = models.CharField(max_length=20)
    mata_kuliah = models.CharField(max_length=50, choices=PILIHAN_MATKUL)
    status_kehadiran = models.CharField(max_length=10, choices=PILIHAN_STATUS)
    waktu_absen = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.nama_mahasiswa} ({self.nim})"