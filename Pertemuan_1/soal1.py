def cariTerbesarKedua(arr):
    if len(arr) < 2:
        return None

    terbesar = kedua = float('-inf')

    for angka in arr:
        if angka > terbesar:
            kedua = terbesar
            terbesar = angka
        elif angka > kedua and angka != terbesar:
            kedua = angka

    return kedua

data = [10, 20, 4, 45, 99, 99, 30]
hasil = cariTerbesarKedua(data)
print(f"Nilai terbesar kedua adalah: {hasil}")