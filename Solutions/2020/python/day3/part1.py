file = open('data.txt', 'r')
# file = open('sample.txt', 'r')
data = file.read().split('\n')

lenline = len(data[0])
count = 0
xp = 0
for i in data:
    if xp >= lenline:
        xp -= lenline
    if i[xp] == '#':
        print(i, xp)
        count += 1
    xp += 3

print(count)