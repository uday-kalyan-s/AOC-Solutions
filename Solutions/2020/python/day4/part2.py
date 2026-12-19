file = open('data.txt', 'r')
# file = open('sample.txt', 'r')
data = file.read().split('\n\n')

def hashify(list):
    list = list.replace('\n', ' ').split(' ')
    dict = {}
    for i in list:
        ty, value = i.split(':')
        dict.update({ty: value})
    return dict

hashmaps = list(map(hashify, data))
count = 0
for i in hashmaps:
    needed = ['byr', 'iyr', 'eyr', 'hgt', 'hcl', 'ecl', 'pid']
    num = 0
    valid = True
    # check if all values exist
    for k in needed:
        if not k in i:
            valid = False
    if valid:
        # manage byr, iyr and eyr cuz they are direct dates
        if not (int(i['byr']) >= 1920 and int(i['byr']) <= 2002 and int(i['iyr']) >= 2010 and int(i['iyr']) <= 2020 and int(i['eyr']) >= 2020 and int(i['eyr']) <= 2030) :
            valid = False
        hgt: str = i['hgt']
        if hgt.endswith('cm'):
            hg = int(hgt.split('cm')[0])
            if not (hg >= 150 and hg <= 193):
                valid = False
        elif hgt.endswith('in'):
            hg = int(hgt.split('in')[0])
            if not (hg >= 59 and hg <= 76):
                valid = False
        else:
            valid = False
        # eyes
        ecl = i['ecl']
        if not (ecl == 'amb' or ecl == 'blu' or ecl == 'brn' or ecl == 'gry' or ecl == 'grn' or ecl == 'hzl' or ecl == 'oth'):
            valid = False
        if len(i['pid']) != 9:
            valid = False
        hcl:str = i['hcl']
        if hcl.startswith('#'):
            chars = ['a', 'b', 'c', 'd', 'e', 'f']
            hcl = hcl[1::]
            if len(hcl) != 6:
                valid = False
            for i in list(hcl):
                if not (i.isnumeric() or (chars.count(i) == 1)):
                    valid = False
                    break
        else:
            valid = False
        count += valid

print(count)