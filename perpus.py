class buku:
    def __init__(self, judul, pengarang, tahun_terbit, genre, penerbit, kode_buku, stok):
        self.judul = judul
        self.pengarang = pengarang
        
        self._tahun_terbit = tahun_terbit
        self._genre = genre
        self._penerbit = penerbit
        
        self.__kode_buku = kode_buku
        self.__stok = stok
        
    def cek_stok(self):
        return self.__stok
    
    def kurang_stok(self):
        if self.__stok > 0:
            self.__stok -= 1
            return True
        return False
    
    def tambah_stok(self):
        self.__stok += 1
        
    
class BukuDigital(buku):
    def __init__(self, judul, pengarang, tahun_terbit, genre, penerbit, kode_buku, stok, format_file):
        super().__init__(judul, pengarang, tahun_terbit, genre, penerbit, kode_buku, stok)
        
        self.format_file = format_file
        
    def tampil_info(self):
        print("===== Buku Digital ======\n")
        print(f"Judul: {self.judul}")
        print(f"Pengarang: {self.pengarang}")
        print(f"Tahun Terbit: {self._tahun_terbit}")
        print(f"Genre: {self._genre}")
        print(f"Penerbit: {self._penerbit}")
        print(f"Format: {self.format_file}")
        print(f"Stok: {self.cek_stok()}\n")
        
        
    def pinjam(self):
        if self.kurang_stok():
            print("Berhasil meminjam buku.\n")
        else:
            print("Stok habis. Tidak dapat meminjam.\n")
            
    def kembalikan(self):
        self.tambah_stok()
        print("Buku berhasil dikembalikan.\n")

        
buku1 = BukuDigital(
    "Harry Potter and the Philosopher's Stone",
    "J.K. Rowling",
    1997,
    "Fantasy",
    "Bloomsbury",
    "B001",
    5,
    "PDF"
)

buku1.tampil_info()

Buku = input("\nIngin meminjam buku? (y/n): ")

if Buku == "y":
    buku1.pinjam()
    buku1.tampil_info()    
else:
    print("Terima kasih telah berkunjung.")
    buku1.tampil_info()  

Kembali = input("\nIngin mengembalikan buku? (y/n): ")
if Kembali == "y":  
    buku1.kembalikan()
    buku1.tampil_info()
else:
    print("Terima kasih telah berkunjung.")
    buku1.tampil_info()
        
        