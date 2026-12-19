file = open('data.txt', 'r')
# file = open('sample.txt', 'r')
data = file.read().split('\n\n')

count = 0
for i in data:
    i = i.replace('\n', ' ').split(' ')
    needed = ['byr', 'iyr', 'eyr', 'hgt', 'hcl', 'ecl', 'pid']
    num = 0
    for j in i:
        for k in needed:
            if j.startswith(k):
                num += 1
    if num == 7:
        count += 1
print(count)