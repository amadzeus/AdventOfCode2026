InputFile = 'day2in.txt'

def load_input():
    with open(InputFile,'r',encoding='utf-8') as file:
        return file.read()

data=load_input()
kolejnosc = {'r':0,
             'v':1,
             'b':2,
             'g':3,
             'y':4,
             'o':5}
newdata = sorted(data, key=kolejnosc.get)

print(newdata[:5])
sequenorg='oygbvr'
licznik = 0
sequen=''



for i in newdata:
    if len(sequen)<7:
        sequen += sequenorg
    print(i)
    print(sequen.index(i))
    licznik += sequen.index(i)+1
    print(licznik)
    sequen=sequen[(sequen.index(i)+1):]
#    print(sequen)




print(sequen)
print(licznik)