nombres = [10, 20, 30]

it = iter(nombres)
print(next(it))
print(next(it))
print(next(it))
# print(next(it))

class Compteur :
    def __init__(self, limite) :
        self.limite = limite
        self.position = 0
    def __iter__(self) :
        return self
    def __next__(self) :
        if self.position < self.limite :
            self.position += 1
            return self.position
        raise StopIteration
    
class DatasetIterator:
    def __init__(self, dataset):
        self.dataset = dataset
        self.index = 0
    def __iter__(self):
        return self
    def __next__(self):
        if self.index < len(self.dataset):
            observation = self.dataset[self.index]
            self.index += 1
            return observation
        raise StopIteration
for nombre in Compteur(5) :
    print(nombre)

def avec_return():
    return [1, 2, 3, 4, 5]
def avec_yield():
    yield 1
    yield 2
    yield 3
    yield 4
    yield 5
for valeur in avec_yield():
    print(valeur)
    
def compteur() :
    print("Debut")
    yield 1
    print("Deuxieme etape")
    yield 2
    print("Troisieme etape")
    yield 3
    print("Fin !")
    
generateur = compteur()
print(next(generateur))
print(next(generateur))
print(next(generateur))
# print(next(generateur))

def generer_nombres(limite):
    for i in range(limite):
        yield i
# Expression génératrice
carres = (x**2 for x in range(5))
for valeur in carres:
    print(valeur)
    
def batch_generator(dataset, batch_size):
    for i in range(0, len(dataset), batch_size):
        yield dataset[i:i + batch_size]
dataset = list(range(100))
for batch in batch_generator(dataset, 10):
    print(batch)
for i in range(0, 15, 2) :
    print(i)