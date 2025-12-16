# Class Buku
class Buku:
    def __init__(self, kode, judul, penulis):
        self.kode = kode
        self.judul = judul
        self.penulis = penulis
        self.status = "Tersedia"

    def info(self):
        return f"{self.kode} | {self.judul} | {self.penulis} | {self.status}"
