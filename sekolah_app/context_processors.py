from .models import ProfilSekolah, TautanTerkait


def sekolah_global(request):
    return {
        'profil': ProfilSekolah.objects.first(),
        'tautan_list': TautanTerkait.objects.all(),
    }