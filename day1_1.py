InputFile = 'day1in.txt'

def load_input():
    with open(InputFile,'r',encoding='utf-8') as file:
        return file.read()

data=load_input()

ideki={}

#print(data)
for line in data.split('\n'):

    if line in ideki:
        ideki[line]+=1
    else:
        ideki[line]=1

print(ideki)

for idek, powt in ideki.items():
    if powt<3:
        print(idek, powt)

#print(361*111*285)
print(148*813*449)
