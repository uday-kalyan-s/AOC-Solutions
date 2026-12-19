file = open('data.txt', 'r')
# file = open('sample.txt', 'r')
data = file.read().split('\n')

def recurse(ll:int, ul:int, ticket: str, curindex: int = 0):
    #base case
    if ul - ll == 0:
        return ul

    half = (ul + ll + 1)/2
    if ticket[curindex] == "F" or ticket[curindex] == 'L':
        return recurse(ll, half - 1, ticket, curindex + 1)
    else:
        return recurse(half, ul, ticket, curindex+1)

maxseatid = 0
for i in data:
    row = recurse(0, 127, i[:7])
    column = recurse(0, 7, i[7::])
    id = row * 8 + column
    if id > maxseatid:
        maxseatid = id

print(maxseatid)

