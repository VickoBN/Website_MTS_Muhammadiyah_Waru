from django.core.management.base import BaseCommand

from sekolah_app.models import (
    DataSekolah, Fasilitas, Guru, Kelas, ProfilSekolah, Program,
    StrukturOrganisasi, TautanTerkait,
)

# Semua data berasal dari dokumen PROFIL MTS MUHAMMADIYAH WARU.
# Jangan menambah data karangan. Telepon dan email tidak ada di dokumen,
# jadi dikosongkan.

MISI = [
    'Meningkatkan ketaqwaan serta terbentuknya jiwa dan perilaku islami.',
    'Mengembangkan Pembelajaran Aktif, Inovatif, Kreatif, Menyenangkan dan Islami (PAIKEMI)',
    'Meningkatkan mutu pendidikan di bidang akademik dan non akademik',
    'Melestarikan dan mengembangkan olah raga, seni, dan budaya',
    'Meningkatkan keterampilan dalam IPTEK',
    'Menanamkan sikap disiplin dalam kehidupan sehari-hari',
    'Mewujudkan lingkungan sekolah yang aman, asri, indah, produktif, dan inovatif',
    'Mampu mengembangkan sikap dan kepribadian untuk bangsa dan negara',
]

PROFIL = {
    'nama_sekolah': 'MTs Muhammadiyah Waru Baki Sukoharjo',
    'tentang': (
        'Madrasah Tsanawiyah Muhammadiyah Waru berdiri di tanah milik Yayasan '
        'Muhammadiyah di Dukuh Waru, Kecamatan Baki. Madrasah ini didirikan agar '
        'dapat mencerdaskan putra bangsa menjadi pribadi yang terampil, cerdas, '
        'dan taqwa, serta menghasilkan kader muslim yang tangguh dan ulet.'
    ),
    'sejarah': (
        'Madrasah Tsanawiyah Muhammadiyah Waru didirikan oleh Yayasan '
        'Muhammadiyah pada Januari 1968 dan mulai beroperasi pada 1974. '
        'Madrasah ini memperoleh status "Disamakan" berdasarkan Keputusan Kepala '
        'Kantor Wilayah Departemen Agama Provinsi Jawa Tengah Nomor '
        'Wk/5a/PP.005/840/2000 pada 12 Maret 2000.'
    ),
    'visi': 'Bertaqwa, Cerdas, Trampil, Disiplin, Sehat, Berwawasan Lingkungan dan Cinta Tanah Air',
    'misi': '\n'.join(MISI),
    'alamat': 'Waru RT 04/V Baki Sukoharjo',
    'telepon': '',
    'email': '',
}

DATA_SEKOLAH = [
    ('Nama Sekolah', 'MTs Muhammadiyah Waru Baki Sukoharjo'),
    ('Nomor Statistik', '121233110009'),
    ('Alamat', 'Waru RT 04/V Baki Sukoharjo'),
    ('Status Sekolah', 'Swasta'),
    ('Jenjang Akreditasi', 'Terakreditasi B (Baik)'),
    ('Nama Yayasan', 'Muhammadiyah'),
    ('Tahun Didirikan', '1968'),
    ('Tahun Beroperasi', '1974'),
    ('Status Tanah', 'Hak Milik/Wakaf'),
    ('Surat Kepemilikan Tanah', 'Sertifikat / Akte'),
    ('Luas Tanah', '790 m²'),
    ('Status Bangunan', 'Milik Pribadi'),
    ('Luas Bangunan', '630 m²'),
]

PIMPINAN = [
    ('Ketua', 'Muh Nur Hasan Al Fathoni, S.S., M.Pd.I'),
    ('Waka Kurikulum', 'Ambar Ratno Suryonugroho, M.Eng., M.Pd'),
    ('Waka Kesiswaan', 'Seri Susanto, S.Pd'),
    ('Waka Humas', 'Drs. Salimul Hadi'),
    ('Waka Sarpras', 'Purwanto, S.Pd'),
    ('Bendahara', 'Sri Prabandani, S.Ag'),
]

GURU_MAPEL = {
    'Matematika': ['Hartini, S.Pd', 'Ana Octavia Cahyaningrum, S.Pd',
                   'Ambar Ratno Suryonugroho, M.Eng., M.Pd'],
    'B. Indonesia': ['Sabar Wiyono, S.Pd', 'Fajar Efriliyanto, S.Pd'],
    'IPA': ['Haryadi, S.Pd', 'Arin Nur Hayati, M.Pd'],
    'IPS': ['Katmi, S.Pd', 'Giharto, S.Pd'],
    'B. Inggris': ['Haryati, S.Pd', 'Mikendah Nurohutri, S.Pd'],
    'Aqidah Akhlak': ['Sri Prabandani, S.Ag', 'Drs. Salimul Hadi',
                      'Wiwik Maryati, S.Pd', 'Mei Rahmaningrum, S.Sos'],
    'B. Arab': ['Muh Nur Hasan Al Fathoni, S.S., M.Pd.I', 'Dhahlia Bunga Veronika, S.Ag'],
    'PJOK': ['Seri Susanto, S.Pd', 'Riski Pradana Bagaskara, S.Pd'],
    "Al Qur'an Hadits": ['Sri Prabandani, S.Ag'],
    'Fiqih': ['Drs. Salimul Hadi', 'Wiwik Maryati, S.Pd'],
    'SKI': ['Drs. Salimul Hadi', 'Wiwik Maryati, S.Pd'],
    'B. Jawa': ['Purwanto, S.Pd', 'Giharto, S.Pd'],
    'Seni Budaya': ['Yusi Wihanarto, S.Sn'],
    'Informatika': ['Giharto, S.Pd', 'Ambar Ratno Suryonugroho, M.Eng., M.Pd'],
    'Prakarya': ['Ambar Ratno Suryonugroho, M.Eng., M.Pd'],
}

STAF = [
    ('Tata Usaha', 'Kurniawati'),
    ('Operator', 'Dzulfiqar Zahid Amirullah'),
    ('Operator', 'Mei Rahmaningrum, S.Sos'),
]

# Tabel Data Guru. Nomor 19 tidak ada di dokumen, jadi tidak diisi.
GURU = [
    ('Muh Nur Hasan Al Fathoni, S.S., M.Pd.I', 'S1 Sastra Arab, Magister Pendidikan Islam'),
    ('Sabar Wiyono, S.Pd', 'S1 Pendidikan Bahasa Indonesia'),
    ('Yusi Wihanarto, S.Sn', 'S1 Sastra Seni'),
    ('Haryati, S.Pd', 'S1 Pendidikan Bahasa Inggris'),
    ('Ambar Ratno Suryonugroho, M.Eng., M.Pd', 'S1 Pendidikan Teknologi Informasi, Magister Pendidikan'),
    ('Drs. Salimul Hadi', 'S1 Tadris IPS'),
    ('Wiwik Maryati, S.Ag', 'S1 Pendidikan Agama Islam'),
    ('Sri Hartini, S.Pd', 'S1 Pendidikan Matematika'),
    ('Sri Prabandani, S.Ag', 'S1 Pendidikan Agama Islam'),
    ('Haryadi, S.Pd', 'S1 PMIPA'),
    ('Arin Nurhayati, M.Pd', 'Magister Pendidikan'),
    ('Katmi, S.Pd', 'S1 Pendidikan Sejarah'),
    ('Giharto, S.Pd', 'S1 Pendidikan Teknologi Informasi'),
    ('Fajar Efriliyanto, S.Pd', 'S1 Pendidikan Bahasa Indonesia'),
    ('Purwanto, S.Pd', 'S1 Pendidikan Bimbingan Konseling'),
    ('Vera Andriyani, S.Psi', 'S1 Psikologi'),
    ('Ana Octavia Cahyaningrum, S.Pd', 'S1 Pendidikan Matematika'),
    ('Okto Kurniawan, S.Pd', 'S1 Pendidikan Kewarganegaraan'),
    ('Mikendah Nurohutri, S.Pd', 'S1 Pendidikan'),
    ('Rizki Pradana Bagaskara, S.Pd', 'S1 Pendidikan'),
]

TENDIK = [
    ('Kurniawati', 'SMA'),
    ('Mei Rahmaningrum, S.Sos', 'S1 Bimbingan dan Konseling Islam'),
    ('Syah Kalis, S.Si', 'S1 Biologi'),
]

# Data siswa per 11 November 2019: (kelas, tingkat, laki-laki, perempuan, wali kelas).
KELAS = [
    ('7A', 7, 18, 10, 'Yusi Wihanarto, S.Sn'),
    ('7B', 7, 20, 0, 'Arin Nurhayati, M.Pd'),
    ('7C', 7, 15, 0, 'Wiwik Maryati, S.Ag'),
    ('8A', 8, 15, 10, 'Haryati, S.Pd'),
    ('8B', 8, 9, 7, 'Sri Hartini, S.Pd'),
    ('9A', 9, 15, 5, 'Mikendah Nurohutri, S.Pd'),
    ('9B', 9, 16, 9, 'Giharto, S.Pd'),
    ('9C', 9, 13, 6, 'Sabar Wiyono, S.Pd'),
    ('9D', 9, 13, 6, 'Haryadi, S.Pd'),
    ('9E', 9, 8, 9, 'Fajar Efriliyanto, S.Pd'),
]

PROGRAM = ['Reguler', 'Tahfidz', 'Multimedia']

FASILITAS = [
    ('Ruang Kelas', '12 ruang'),
    ('Kantor', '1 ruang'),
    ('Mushola', '1 ruang'),
    ('R. BK', '1 ruang'),
    ('Kamar Mandi Putra', '5 ruang'),
    ('Kamar Mandi Putri', '4 ruang'),
    ('Lapangan Futsal', '1'),
    ('Lapangan Voli', '1'),
    ('Lab. Komputer', '1 ruang'),
    ('Ruang TU', '1 ruang'),
    ('Ruang Kepala', '1 ruang'),
    ('KM. Guru', '2 ruang'),
    ('Koperasi', '1 ruang'),
    ('UKS', '1 ruang'),
    ('Parkir', '1'),
]

TAUTAN = [
    ('PP Muhammadiyah', 'https://muhammadiyah.or.id', 1),
    # WAJIB ditambah: situs resmi PDM Kabupaten Sukoharjo dan PWM Jawa Tengah.
    # Cari URL-nya, buka satu per satu sampai terbukti bisa diakses, baru tambahkan.
]


class Command(BaseCommand):
    help = 'Mengisi data riil MTs Muhammadiyah Waru.'

    def handle(self, *args, **options):
        self.isi_profil()
        self.isi_data_sekolah()
        self.isi_struktur()
        self.isi_guru()
        self.isi_kelas()
        self.isi_program()
        self.isi_fasilitas()
        self.isi_tautan()
        self.stdout.write(self.style.SUCCESS('Data MTs Muhammadiyah Waru berhasil diisi.'))

    def isi_profil(self):
        profil = ProfilSekolah.objects.first() or ProfilSekolah()
        for kolom, nilai in PROFIL.items():
            if hasattr(profil, kolom):
                setattr(profil, kolom, nilai)
        profil.save()

    def isi_data_sekolah(self):
        for urutan, (label, nilai) in enumerate(DATA_SEKOLAH, start=1):
            DataSekolah.objects.update_or_create(
                label=label, defaults={'nilai': nilai, 'urutan': urutan},
            )

    def simpan_struktur(self, kelompok, jabatan, nama, urutan):
        StrukturOrganisasi.objects.update_or_create(
            jabatan=jabatan, nama=nama,
            defaults={'kelompok': kelompok, 'urutan': urutan},
        )

    def isi_struktur(self):
        kelompok = StrukturOrganisasi.Kelompok
        urutan = 0
        for jabatan, nama in PIMPINAN:
            urutan += 1
            self.simpan_struktur(kelompok.PIMPINAN, jabatan, nama, urutan)
        for mapel, daftar_nama in GURU_MAPEL.items():
            for nama in daftar_nama:
                urutan += 1
                self.simpan_struktur(kelompok.GURU_MAPEL, f'Guru Mapel {mapel}', nama, urutan)
        for jabatan, nama in STAF:
            urutan += 1
            self.simpan_struktur(kelompok.STAF, jabatan, nama, urutan)

    def isi_guru(self):
        for jenis, daftar in ((Guru.Jenis.GURU, GURU), (Guru.Jenis.TENDIK, TENDIK)):
            for urutan, (nama, pendidikan) in enumerate(daftar, start=1):
                Guru.objects.update_or_create(
                    nama=nama,
                    defaults={'pendidikan': pendidikan, 'jenis': jenis, 'urutan': urutan},
                )

    def isi_kelas(self):
        for nama, tingkat, laki, perempuan, wali in KELAS:
            Kelas.objects.update_or_create(
                nama=nama,
                defaults={
                    'tingkat': tingkat, 'laki_laki': laki,
                    'perempuan': perempuan, 'wali_kelas': wali,
                },
            )

    def isi_program(self):
        for urutan, nama in enumerate(PROGRAM, start=1):
            Program.objects.update_or_create(nama=nama, defaults={'urutan': urutan})

    def isi_fasilitas(self):
        for urutan, (nama, jumlah) in enumerate(FASILITAS, start=1):
            Fasilitas.objects.update_or_create(
                nama=nama, defaults={'jumlah': jumlah, 'urutan': urutan},
            )

    def isi_tautan(self):
        for nama, url, urutan in TAUTAN:
            TautanTerkait.objects.get_or_create(
                nama=nama, defaults={'url': url, 'urutan': urutan},
            )