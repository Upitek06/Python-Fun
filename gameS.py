def Level():
    print("Pilih tingkat kesulitan:")
    print("1. Mudah (1-25)")
    print("2. Sedang (1-50)")
    print("3. Sulit (1-150)")
    pilih = input("Pilih tingkat kesulitan (1/2/3): ")
    if pilih == '1':
        mudah()
    if pilih == '2':
        sedang()    
    if pilih == '3':
        sulit()
        

def mudah():
    import random
    angka_rahasia = random.randint(1, 25)
    tebakan = None
    percobaan = 5
    print("Tebak angka antara 1 sampai 25!")
    print(f"Anda memiliki {percobaan} kesempatan menebak")
    while tebakan != angka_rahasia:
        tebakan = int(input("Masukkan tebakan Anda: "))
        percobaan -= 1
        if percobaan == 0:
            print(f"Kesempatan anda habis! Angka rahasianya: {angka_rahasia}")
            print(f"Apakah anda ingin bermain lagi?")
            print("1. Ya")
            print("2. Ganti Level")
            print("3. Tidak")
            pilih = input("Pilih opsi (1/2/3): ")
            if pilih == '1':
                mudah()
            elif pilih == '2':
                Level()
            elif pilih == '3':
                print("Terima kasih telah bermain!")
                exit()
        if tebakan < angka_rahasia:
            print("Terlalu rendah! Coba lagi.")
            print(f"Kesempatan tersisa: {percobaan}")
        elif tebakan > angka_rahasia:
            print("Terlalu tinggi! Coba lagi.")
            print(f"Kesempatan tersisa: {percobaan}")
        else:
            print(f"Selamat! Anda menebak angka {angka_rahasia} dengan {5-percobaan} percobaan.")
            print("Apakah anda ingin bermain lagi?")
            print("1. Ya")
            print("2. Ganti Level")
            print("3. Tidak")
            pilih = input("Pilih opsi (1/2/3): ")
            if pilih == '1':
                mudah()
            elif pilih == '2':
                Level()
            elif pilih == '3':
                print("Terima kasih telah bermain!")
                exit()


def sedang():
    import random
    angka_rahasia = random.randint(1, 50)
    tebakan = None
    percobaan = 7
    print(f"Anda memiliki {percobaan} kesempatan menebak")
    if percobaan == 0:
        print(f"Kesempatan anda habis! Angka rahasianya: {angka_rahasia}")
        print(f"Apakah anda ingin bermain lagi?")
        print("1. Ya")
        print("2. Ganti Level")
        print("3. Tidak")
        pilih = input("Pilih opsi (1/2/3): ")
        if pilih == '1':
            mudah()
        elif pilih == '2':
            Level()
        elif pilih == '3':
            print("Terima kasih telah bermain!")
            exit()
    print("Tebak angka antara 1 sampai 50!")
    print(f"Anda memiliki {percobaan} kesempatan menebak")
    while tebakan != angka_rahasia:
        tebakan = int(input("Masukkan tebakan Anda: "))
        percobaan -= 1
        if tebakan < angka_rahasia:
            print("Terlalu rendah! Coba lagi.")
            print(f"Kesempatan tersisa: {percobaan}")
        elif tebakan > angka_rahasia:
            print("Terlalu tinggi! Coba lagi.")
            print(f"Kesempatan tersisa: {percobaan}")
        else:
            print(f"Selamat! Anda menebak angka {angka_rahasia} dengan {7-percobaan} percobaan.")
            print("Apakah anda ingin bermain lagi?")
            print("1. Ya")
            print("2. Ganti Level")
            print("3. Tidak")
            pilih = input("Pilih opsi (1/2/3): ")
            if pilih == '1':
                mudah()
            elif pilih == '2':
                Level()
            elif pilih == '3':
                print("Terima kasih telah bermain!")
                exit()


def sulit():
    import random
    angka_rahasia = random.randint(1, 150)
    tebakan = None
    percobaan = 9
    print(f"Anda memiliki {percobaan} kesempatan menebak")
    if percobaan == 0:
        print(f"Kesempatan anda habis! Angka rahasianya: {angka_rahasia}")
        print(f"Apakah anda ingin bermain lagi?")
        print("1. Ya")
        print("2. Ganti Level")
        print("3. Tidak")
        pilih = input("Pilih opsi (1/2/3): ")
        if pilih == '1':
            mudah()
        elif pilih == '2':
            Level()
        elif pilih == '3':
            print("Terima kasih telah bermain!")
            exit()
    print("Tebak angka antara 1 sampai 150!")
    print(f"Anda memiliki {percobaan} kesempatan menebak")
    while tebakan != angka_rahasia:
        tebakan = int(input("Masukkan tebakan Anda: "))
        percobaan -= 1
        if tebakan < angka_rahasia:
            print("Terlalu rendah! Coba lagi.")
            print(f"Kesempatan tersisa: {percobaan}")
        elif tebakan > angka_rahasia:
            print("Terlalu tinggi! Coba lagi.")
            print(f"Kesempatan tersisa: {percobaan}")
        else:
            print(f"Selamat! Anda menebak angka {angka_rahasia} dengan {9-percobaan} percobaan.")
            print("Apakah anda ingin bermain lagi?")
            print("1. Ya")
            print("2. Ganti Level")
            print("3. Tidak")
            pilih = input("Pilih opsi (1/2/3): ")
            if pilih == '1':
                mudah()
            elif pilih == '2':
                Level()
            elif pilih == '3':
                print("Terima kasih telah bermain!")
                exit()


def menu():
    print("Selamat Datang di Game Tebak Angka!")
    print("1. Mulai Game")
    print("2. Keluar")
    pilihan = input("Pilih opsi (1/2): ")
    if pilihan == '1':
        Level()
    if pilihan == '2':
        print("Terima kasih telah bermain!")
        exit()

start = menu()