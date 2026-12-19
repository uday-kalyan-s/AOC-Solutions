file = open('data.txt', 'r')
# file = open('sample.txt', 'r')
data = file.read().split('\n')

count = 0
for i in data:
    info, pswd = i.split(':')
    pswd = pswd.strip()
    info, char = info.split(' ')
    ll, ul = info.split('-')
    ct = pswd.count(char)
    if ct >= int(ll) and ct <= int(ul):
        count += 1

print(count)