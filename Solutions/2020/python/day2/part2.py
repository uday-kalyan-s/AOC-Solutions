file = open('data.txt', 'r')
# file = open('sample.txt', 'r')
data = file.read().split('\n')

count = 0
for i in data:
    info, pswd = i.split(':')
    pswd = pswd.strip()
    info, char = info.split(' ')
    p1, p2 = info.split('-')
    p1 = int(p1) - 1
    p2 = int(p2)- 1
    if (pswd[p1] == char) ^ (pswd[p2] == char):
        count += 1

print(count)