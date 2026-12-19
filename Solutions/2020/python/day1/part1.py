file = open('data.txt', 'r')
data = file.read().split('\n')

ans = 0

for i in data:
    for j in data:
        if int(i) + int(j) == 2020:
            ans = int(i) * int(j)
            break

print(ans)