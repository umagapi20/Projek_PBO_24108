# Class Perpustakaan
class Perpustakaan:
    def __init__(self):
        self.buku_list = []
        self.anggota_list = []

    def tambah_buku(self, buku):
        self.buku_list.append(buku)

    def tambah_anggota(self, anggota):
        self.anggota_list.append(anggota)

    def tampil_buku(self):
        for buku in self.buku_list:
            print(buku.info())

    def tampil_anggota(self):
        for anggota in self.anggota_list:
            print(anggota.info())
