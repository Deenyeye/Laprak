n = int(input("Masukan n :"))
total = 0
for i in range(1,11):
    hasil = n * i
    total += hasil
    print(f"{n:>3} x {i} = {hasil:>3}")
print(f"Total = {total}")