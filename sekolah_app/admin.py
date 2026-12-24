from django.contrib import admin

from .models import DataSekolah, Guru, Kelas, ProfilSekolah, StrukturOrganisasi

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