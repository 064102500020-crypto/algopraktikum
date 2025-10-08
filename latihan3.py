"""ulangi = 0

while (ulangi < 20 ):
    print("kuulangi ", ulangi, " kali")
    ulangi = ulangi + 1
"""
"""
for i in range (5):
    print("nilai i adalah ", i)

for i in range (3,10):
    print("kuulangi sebanyak ", i, "kali")

for i in range(30,20,-2):
    print("aku mundur dari 30 ", i)
"""
"""
# Program Python yang ringkas

for i in range(8, 1, -1):
    print(str(i) * i)

# Keluaran/Output:
# 7777777
# 666666
# 55555
# 4444
# 333
# 22
"""
while True:
    try:
        T, B = int(input("Tahun: ")), int(input("Bulan (1-12): "))
        if 1 <= B <= 12:
                K = (T % 400 == 0) or (T % 4 == 0 and T % 100 != 0)
                H = 29 if B == 2 and K else (28 if B == 2 else (30 if B in [4, 6, 9, 11] else 31))
                print(f"✅ {B}/{T} = {H} hari.\n")
                if input("Lanjut? (y/n): ").lower() != 'y': break
                else: print("❌ Bulan harus 1-12.")
    except ValueError: print("❗ Input harus angka.\n")

