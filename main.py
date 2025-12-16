from buku import Buku
from anggota import Mahasiswa, Dosen
from perpustakaan import Perpustakaan

# Membuat objek perpustakaan
perpus = Perpustakaan()

# Menambahkan buku
perpus.tambah_buku(Buku("B01", "Pemrograman Python", "Guido"))
perpus.tambah_buku(Buku("B02", "Pemrograman Berorientasi Objek", "UMMU"))

# Menambahkan anggota
perpus.tambah_anggota(Mahasiswa("M01", "Andi"))
perpus.tambah_anggota(Dosen("D01", "Budi"))

# Menampilkan data
print("=== DATA BUKU ===")
perpus.tampil_buku()

print("\n=== DATA ANGGOTA ===")
perpus.tampil_anggota()
