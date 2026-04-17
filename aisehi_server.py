M = input()
bin_m = bin(ord(M))

ans = ""
for b in bin_m:
    if b != 'b':
        ans += b

print(ans)