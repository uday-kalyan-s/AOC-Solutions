file = open('data.txt', 'r')
data = file.read().split('\n')

ans = 0

for i in data:
    for j in data:
        for k in data:
            if int(i) + int(j) + int(k) == 2020:
                ans = int(i) * int(j) * int(k)
                break

print(ans)