class DompetDigital:
    def __init__(self, nama_pemilik, saldo_awal, password):
        self.nama_pemilik = nama_pemilik
        self.__saldo = saldo_awal
        self.__password = password

    def __verifikasi(self, password):
        return password == self.__password

    def top_up(self, jumlah, password):
        if self.__verifikasi(password):
            self.__saldo += jumlah
            print(f"✔ Top up berhasil. Saldo sekarang: {self.__saldo}")
        else:
            print("✖ Password salah. Top up gagal.")

    def bayar(self, jumlah, password):
        if not self.__verifikasi(password):
            print("✖ Password salah. Transaksi gagal.")
            return

        if self.__saldo >= jumlah:
            self.__saldo -= jumlah
            print(f"✔ Pembayaran berhasil. Sisa saldo: {self.__saldo}")
        else:
            print("✖ Saldo tidak cukup.")

    def cek_saldo(self):
        print(f"💰 Saldo {self.nama_pemilik}: {self.__saldo}")


print("=== SISTEM DOMPET DIGITAL ===")

nama = input("Masukkan nama: ")
saldo_awal = int(input("Masukkan saldo awal: "))
password = input("Buat password: ")

dompet = DompetDigital(nama, saldo_awal, password)

while True:
    print("\nMenu:")
    print("1. Cek Saldo")
    print("2. Top Up")
    print("3. Bayar")
    print("4. Keluar")

    pilihan = input("Pilih menu: ")

    if pilihan == "1":
        dompet.cek_saldo()

    elif pilihan == "2":
        jumlah = int(input("Jumlah top up: "))
        pw = input("Masukkan password: ")
        dompet.top_up(jumlah, pw)

    elif pilihan == "3":
        jumlah = int(input("Jumlah bayar: "))
        pw = input("Masukkan password: ")
        dompet.bayar(jumlah, pw)

    elif pilihan == "4":
        print("Keluar dari sistem.")
        break

    else:
        print("Pilihan tidak valid.")