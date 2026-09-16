from curses import wrapper


def mon_decorateur(fonction) :
    def wrapper() :
        print("Avant l'execution")
        fonction()
        print("Apres execution")
    return wrapper

""" Ceci est equivalent a predire = mon_decorateur(predire)"""
@mon_decorateur 
def predire() :
    print("Prediction effectuee")
    
predire() 

def mon_decorateur(fonction):
    def wrapper(*args, **kwargs):
        print('Début du traitement')
        resultat = fonction(*args, **kwargs)
        print('Fin du traitement')
        return resultat
    return wrapper

@mon_decorateur
def addition(a, b):
    return a + b
print(addition(10, 20))


# Decorateur et mesure du temps
import time 
from functools import wraps

def mesurer_temps(fonction) :
    @wraps(fonction)
    def wrapper(* args, **kwargs) :
        debut = time.perf_counter()
        resultat = fonction(* args, ** kwargs) 
        fin = time.perf_counter()
        print(f'Temps : {fin - debut:.6f} secondes')
        return resultat
    return wrapper

@mesurer_temps
def calculer() :
    return sum(range(1_000_000))

print(calculer())
print(1_000_000)

# Exercice 1
it = iter(range(5, 26, 5))
for i in range(5) :
    print(next(it))
    
class PairIterator :
    def __init__(self, limite) :
        self.limite = limite
        self.position = -2
    def __iter__(self) :
        return self
    def __next__(self) :
        if self.position + 2 <= self.limite :
            self.position += 2
            return self.position
        raise StopIteration
    
for nombrePair in PairIterator(0) :
    print(nombrePair)
    
def generer_carre(n) :
    for i in range (1, n+1) :
        yield i*i
        
generateur = generer_carre(5)
for i in range(5) :
    print(next(generateur))
    
def paire(debut, fin) :
    """ generateur de nombre paire entre debut et fin"""
    try :
        for nombre in range(debut, fin+1) :
            if nombre % 2 == 0 :
                yield nombre
    except StopIteration :
        pass
            
generateur = paire(0, 12)
for nombrePaire in range(13) :
    try :
        print(next(generateur))
    except StopIteration :
        pass