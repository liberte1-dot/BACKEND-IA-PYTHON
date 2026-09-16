class Utilisateur :
    nombreUtilisateur = 0
    
    def __init__(self, nom, age) :
        self.nom = nom
        self.age = age
        Utilisateur.nombreUtilisateur += 1
        
    def afficher_profil(self) :
        print(f"Nom : {self.nom}, Age : {self.age}")
        
    @staticmethod
    def is_age(age) :
        return age >= 0
        
    @classmethod
    def nombre_utilisateur(cls) :
        print("Il y a en tout : {0} utilisateur(s)".format(cls.nombreUtilisateur))
class Patient(Utilisateur) :
    def consulter_dossier(self) :
        print(f"Consultation du dossier")
        
class Infirmiere(Utilisateur) :
    def suivi_patient(self) :
        print("Suivi du patient")
        
class Personne :
    total_personne = 0
    def __init__(self, nom, age) :
        self._nom = nom
        self._age = age
    @property
    def _age(self) :
        return self.__age
    @_age.setter
    def _age(self, valeur):
        if valeur < 0:
            raise ValueError("Âge invalide")
        self.__age = valeur
        
# Les classes abstraites
from abc import ABC, abstractmethod

class Animal(ABC) :
    @abstractmethod
    def aboyer(self) :
        pass
        
class Chien(Animal) :
    def aboyer(self) :
        print("WAOUAF WAOUAF !!!")


if __name__ == "__main__" :
    patient = Patient("Alice", 35)
    patient.afficher_profil()
    patient.consulter_dossier()
    print("Nombre d'utilisateur :", Patient.nombreUtilisateur)
    print("-10 ans est il est un age correct ? ", Utilisateur.is_age(-10))
    p = Personne("Tom", 35)
    print(p._age) # lecture contrôlée
    p._age = 40  # modification contrôlée
    
    # Classe abstraite
    chien = Chien()
    chien.aboyer()
