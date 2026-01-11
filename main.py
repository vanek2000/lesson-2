class Tvaruna:
    height = 170
    weight = 50

class dog(Tvaruna):
    pass

class cat(Tvaruna):
    height = 100

sobaka = dog()
cot = cat()
print(sobaka.height)
print(cot.weight)
