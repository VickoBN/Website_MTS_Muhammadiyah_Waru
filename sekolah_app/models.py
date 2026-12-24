from django.core.exceptions import ValidationError
from django.db import models


class ProfilSekolah(models.Model):
    nama_sekolah = models.CharField(max_length=150)
    npsn = models.CharField(max_length=20, blank=True)
    akreditasi = models.CharField(max_length=10, blank=True)
    alamat = models.TextField(blank=True)
    telepon = models.CharField(max_length=30, blank=True)
    email = models.EmailField(blank=True)
    website = models.URLField(blank=True)
    sejarah = models.TextField(blank=True)
    visi = models.TextField(blank=True)
    misi = models.TextField(blank=True, help_text='Satu poin per baris.')
    sambutan_kepsek = models.TextField(blank=True)
    foto_kepsek = models.ImageField(upload_to='profil/', blank=True, null=True)
    logo = models.ImageField(upload_to='profil/', blank=True, null=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Profil Sekolah'
        verbose_name_plural = 'Profil Sekolah'

    def __str__(self):
        return self.nama_sekolah

    def save(self, *args, **kwargs):
        if not self.pk and ProfilSekolah.objects.exists():
            raise ValidationError('Hanya boleh ada satu data Profil Sekolah.')
        super().save(*args, **kwargs)


class DataSekolah(models.Model):
    KATEGORI_CHOICES = [
        ('statistik', 'Statistik'),
        ('identitas', 'Identitas'),
        ('lainnya', 'Lainnya'),
    ]

    kategori = models.CharField(max_length=20, choices=KATEGORI_CHOICES, default='statistik')
    label = models.CharField(max_length=100)
    nilai = models.CharField(max_length=100)
    urutan = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['kategori', 'urutan', 'id']
        verbose_name = 'Data Sekolah'
        verbose_name_plural = 'Data Sekolah'

    def __str__(self):
        return f'{self.label}: {self.nilai}'