InputFile = 'day2in.txt'

def load_input():
    with open(InputFile,'r',encoding='utf-8') as file:
        return file.read()

data=load_input()

print(data[:5])
sequenorg='oygbvr'
licznik = 0
sequen=''

for i in data:
    if len(sequen)<7:
        sequen += sequenorg
    print(i)
    print(sequen.index(i))
    licznik += sequen.index(i)+1
    print(licznik)
    sequen=sequen[(sequen.index(i)+1):]
    print(sequen)




print(sequen)
print(licznik)