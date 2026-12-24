from django.contrib import admin

from .models import (
    Agenda, Berita, DataSekolah, Dokumen, Fasilitas, Guru, Kelas,
    PesanMasuk, ProfilSekolah, Program, StrukturOrganisasi, TautanTerkait,
)

admin.site.site_header = 'Admin Website MTs Muhammadiyah Waru'
admin.site.site_title = 'Admin MTs Muhammadiyah Waru'
admin.site.index_title = 'Kelola konten website'


@admin.register(ProfilSekolah)
class ProfilSekolahAdmin(admin.ModelAdmin):
    list_display = ('nama_sekolah', 'telepon', 'email')

    def has_add_permission(self, request):
        return not ProfilSekolah.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(DataSekolah)
class DataSekolahAdmin(admin.ModelAdmin):
    list_display = ('label', 'nilai', 'urutan')
    list_editable = ('urutan',)


@admin.register(StrukturOrganisasi)
class StrukturOrganisasiAdmin(admin.ModelAdmin):
    list_display = ('nama', 'jabatan', 'kelompok', 'urutan')
    list_editable = ('urutan',)
    list_filter = ('kelompok',)
    search_fields = ('nama', 'jabatan')


@admin.register(Guru)
class GuruAdmin(admin.ModelAdmin):
    list_display = ('nama', 'pendidikan', 'jenis', 'urutan')
    list_editable = ('urutan',)
    list_filter = ('jenis',)
    search_fields = ('nama',)


@admin.register(Kelas)
class KelasAdmin(admin.ModelAdmin):
    list_display = ('nama', 'tingkat', 'wali_kelas', 'laki_laki', 'perempuan', 'jumlah')
    list_filter = ('tingkat',)
    search_fields = ('nama', 'wali_kelas')


@admin.register(Program)
class ProgramAdmin(admin.ModelAdmin):
    list_display = ('nama', 'urutan')
    list_editable = ('urutan',)


@admin.register(Fasilitas)
class FasilitasAdmin(admin.ModelAdmin):
    list_display = ('nama', 'jumlah', 'urutan')
    list_editable = ('urutan',)
    search_fields = ('nama',)


@admin.register(Berita)
class BeritaAdmin(admin.ModelAdmin):
    list_display = ('judul', 'status', 'tanggal_terbit')
    list_filter = ('status',)
    search_fields = ('judul', 'ringkasan')
    prepopulated_fields = {'slug': ('judul',)}
    date_hierarchy = 'tanggal_terbit'


@admin.register(Agenda)
class AgendaAdmin(admin.ModelAdmin):
    list_display = ('nama_kegiatan', 'waktu_mulai', 'tempat')
    list_filter = ('waktu_mulai',)
    search_fields = ('nama_kegiatan', 'tempat')


@admin.register(Dokumen)
class DokumenAdmin(admin.ModelAdmin):
    list_display = ('judul', 'tanggal_unggah')
    search_fields = ('judul',)


@admin.register(TautanTerkait)
class TautanTerkaitAdmin(admin.ModelAdmin):
    list_display = ('nama', 'url', 'urutan')
    list_editable = ('urutan',)

@admin.register(PesanMasuk)
class PesanMasukAdmin(admin.ModelAdmin):
    list_display = ('subjek', 'nama', 'email', 'waktu_kirim', 'sudah_dibaca')
    list_filter = ('sudah_dibaca', 'waktu_kirim')
    search_fields = ('nama', 'email', 'subjek')
    readonly_fields = ('nama', 'email', 'subjek', 'pesan', 'waktu_kirim')

    def has_add_permission(self, request):
        return False