from django.core.exceptions import ValidationError
from django.db import models
from django.core.exceptions import ValidationError
from django.db import models
from django.utils import timezone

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


class StrukturOrganisasi(models.Model):
    class Kelompok(models.TextChoices):
        PIMPINAN = 'pimpinan', 'Pimpinan madrasah'
        GURU_MAPEL = 'guru_mapel', 'Guru mata pelajaran'
        STAF = 'staf', 'Tata usaha dan operator'

    nama = models.CharField(max_length=150)
    jabatan = models.CharField(max_length=100)
    kelompok = models.CharField(max_length=20, choices=Kelompok.choices)
    urutan = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['urutan', 'id']
        verbose_name = 'Struktur organisasi'
        verbose_name_plural = 'Struktur organisasi'

    def __str__(self):
        return f'{self.jabatan}: {self.nama}'


class Guru(models.Model):
    class Jenis(models.TextChoices):
        GURU = 'guru', 'Guru'
        TENDIK = 'tendik', 'Tenaga kependidikan'

    nama = models.CharField(max_length=150)
    pendidikan = models.CharField(max_length=150, blank=True)
    jenis = models.CharField(max_length=10, choices=Jenis.choices, default=Jenis.GURU)
    urutan = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['urutan', 'nama']
        verbose_name_plural = 'Guru dan tenaga kependidikan'

    def __str__(self):
        return self.nama


class Kelas(models.Model):
    class Tingkat(models.IntegerChoices):
        KELAS_7 = 7, 'Kelas 7'
        KELAS_8 = 8, 'Kelas 8'
        KELAS_9 = 9, 'Kelas 9'

    nama = models.CharField(max_length=10, help_text='Contoh: 7A')
    tingkat = models.PositiveSmallIntegerField(choices=Tingkat.choices)
    laki_laki = models.PositiveIntegerField(default=0)
    perempuan = models.PositiveIntegerField(default=0)
    wali_kelas = models.CharField(max_length=150, blank=True)

    class Meta:
        ordering = ['nama']
        verbose_name_plural = 'Kelas'

    def __str__(self):
        return self.nama

    @property
    def jumlah(self):
        return self.laki_laki + self.perempuan

class BeritaQuerySet(models.QuerySet):
    def terbit(self):
        return self.filter(
            status=Berita.Status.TERBIT,
            tanggal_terbit__lte=timezone.now(),
        )


class Berita(models.Model):
    class Status(models.TextChoices):
        DRAF = 'draf', 'Draf'
        TERBIT = 'terbit', 'Terbit'

    judul = models.CharField(max_length=200)
    slug = models.SlugField(max_length=220, unique=True, blank=True)
    ringkasan = models.CharField(max_length=300)
    isi = models.TextField()
    gambar_sampul = models.ImageField(upload_to='berita/', blank=True)
    sumber_url = models.URLField(blank=True, help_text='Tautan berita asli, jika ada.')
    tanggal_terbit = models.DateTimeField(default=timezone.now)
    status = models.CharField(max_length=10, choices=Status.choices, default=Status.DRAF)

    objects = BeritaQuerySet.as_manager()

    class Meta:
        ordering = ['-tanggal_terbit']
        verbose_name_plural = 'Berita'

    def __str__(self):
        return self.judul

    def save(self, *args, **kwargs):
        if not self.slug:
            dasar = slugify(self.judul)[:200] or 'berita'
            slug, nomor = dasar, 2
            while Berita.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f'{dasar}-{nomor}'
                nomor += 1
            self.slug = slug
        super().save(*args, **kwargs)
class Program(models.Model):
    nama = models.CharField(max_length=100)
    deskripsi = models.TextField(blank=True)
    urutan = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['urutan', 'nama']
        verbose_name = 'Program kelas'
        verbose_name_plural = 'Program kelas'

    def __str__(self):
        return self.nama


class Fasilitas(models.Model):
    nama = models.CharField(max_length=100)
    jumlah = models.CharField(max_length=30, help_text='Contoh: 12 ruang')
    urutan = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['urutan', 'nama']
        verbose_name_plural = 'Fasilitas'

    def __str__(self):
        return self.nama


class Agenda(models.Model):
    nama_kegiatan = models.CharField(max_length=200)
    waktu_mulai = models.DateTimeField()
    tempat = models.CharField(max_length=200, blank=True)
    keterangan = models.TextField(blank=True)

    class Meta:
        ordering = ['waktu_mulai']
        verbose_name_plural = 'Agenda'

    def __str__(self):
        return self.nama_kegiatan


class Dokumen(models.Model):
    judul = models.CharField(max_length=200)
    keterangan = models.TextField(blank=True)
    berkas = models.FileField(upload_to='dokumen/', blank=True)
    tautan_eksternal = models.URLField(blank=True, help_text='Isi jika dokumen berupa tautan.')
    tanggal_unggah = models.DateField(default=timezone.localdate)

    class Meta:
        ordering = ['-tanggal_unggah']
        verbose_name_plural = 'Dokumen'

    def __str__(self):
        return self.judul


class TautanTerkait(models.Model):
    nama = models.CharField(max_length=150)
    url = models.URLField()
    urutan = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['urutan', 'nama']
        verbose_name_plural = 'Tautan terkait'

    def __str__(self):
        return self.nama


class PesanMasuk(models.Model):
    nama = models.CharField(max_length=150)
    email = models.EmailField()
    subjek = models.CharField(max_length=200)
    pesan = models.TextField()
    waktu_kirim = models.DateTimeField(auto_now_add=True)
    sudah_dibaca = models.BooleanField(default=False)

    class Meta:
        ordering = ['-waktu_kirim']
        verbose_name_plural = 'Pesan masuk'

    def __str__(self):
        return f'{self.subjek} dari {self.nama}'
