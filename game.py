import random

print("=== GAME TEBAK PINTU BERHADIAH ===")
print("Ada 3 Pintu (1, 2, 3). Di balik satu pintu ada Mobil!")

pintu_hadiah = random.randint(1, 3)

pilihan = int(input("Pilih pintu pilihanmu (1/2/3): "))

print(f"Pintu yang terbuka adalah pintu nomor: {pintu_hadiah}")

if pilihan == pintu_hadiah:
    print("SELAMAT! Kamu dapet Mobil Baru! 🎉")
else:
    print("ZONK! Kamu dapet Zonk. Coba lagi ya! 💀")