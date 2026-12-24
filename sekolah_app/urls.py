from django.urls import path
from . import placeholder


app_name = 'sekolah_app'

urlpatterns = [
    path('', placeholder.sementara, name='beranda'),
    path('profil/', placeholder.sementara, name='profil'),
    path('struktur/', placeholder.sementara, name='struktur'),
    path('guru/', placeholder.sementara, name='guru'),
    path('siswa/', placeholder.sementara, name='siswa'),
    path('program-fasilitas/', placeholder.sementara, name='program_fasilitas'),
    path('berita/', placeholder.sementara, name='berita_list'),
    path('berita/<slug:slug>/', placeholder.sementara, name='berita_detail'),
    path('agenda/', placeholder.sementara, name='agenda'),
    path('unduhan/', placeholder.sementara, name='unduhan'),
    path('kontak/', placeholder.sementara, name='kontak'),
]