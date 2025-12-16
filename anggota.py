# Class Induk Anggota
class Anggota:
    def __init__(self, id_anggota, nama):
        self.__id = id_anggota      # Encapsulation
        self.__nama = nama          # Encapsulation

    def info(self):
        return f"ID: {self.__id}, Nama: {self.__nama}"


# Inheritance
class Mahasiswa(Anggota):
    def info(self):                # Polymorphism
        return "Mahasiswa - " + super().info()


class Dosen(Anggota):
    def info(self):                # Polymorphism
        return "Dosen - " + super().info()
