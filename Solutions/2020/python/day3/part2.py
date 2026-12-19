file = open('data.txt', 'r')
# file = open('sample.txt', 'r')
data = file.read().split('\n')

def ctrs(r: int, d: int) -> int :
    lenline = len(data[0])
    count = 0
    xp = 0
    i = 0
    while i < len(data):
        if xp >= lenline:
            xp -= lenline
        if data[i][xp] == '#':
            count += 1
        xp += r
        i += d
    return count

print(ctrs(1,1)* ctrs(3,1)* ctrs(5,1)*ctrs(7,1)*ctrs(1,2))
