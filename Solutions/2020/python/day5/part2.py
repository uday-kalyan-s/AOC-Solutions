file = open('seatids.txt','r')
data =file.read().split('\n')

for i in data:
    for j in data:
        if int(i) - int(j) == 2:
            id = int(j) + 1
            if data.count(str(id)) != 1:
                print(id)