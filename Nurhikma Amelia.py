
if nilai < 0 or nilai > 100:
    print("Input nilai tidak valid")
elif 85 <= nilai <= 100:
    print("Nilai: A")
elif 80 <= nilai < 85:
    print("Nilai: B")
elif 75 <= nilai <= 79:
    print("Nilai: C")
elif 50 <= nilai <= 74:
    print("Nilai: D")
else:
    print("Tidak Lulus, Anda perlu melakukan remedial")