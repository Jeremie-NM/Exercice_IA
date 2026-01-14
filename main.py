import numpy as np

class Vehicule: 
    def __init__(self, marque, annee):
        self.marque= marque
        self.annee= annee
        self.vitesse= 0
        self.position= np.array((0,0))

    def accelerer(self, augmentation):
        self.vitesse= self.vitesse + augmentation
        print(f"Le vehicule {self.marque} acceélère")
        print(f"vitesse: {self.vitesse} km/h")

    def avancer(self, x, y):
        #operation vectorielle Numpy
        mouvement= np.array((x,y))
        self.position= self.position + mouvement
        print(f"Position: {self.position}")
    
    def reculer(self, x, y):
        mouvement= np.array((x,y))
        self.position= self.position - mouvement
        print(f"Le vehicule {self.marque} recule")
        print(f"Position: {self.position}")
    
    def freiner(self, reduction):
        self.vitesse= max(0, self.vitesse - reduction)
        print(f"Le vehicule {self.marque} freine")
        print(f"vitesse: {self.vitesse} km/h")

class Voiture(Vehicule):
    def __init__(self, marque, annee, nombre_portes):
        super().__init__(marque, annee)
        self.nombre_portes= nombre_portes

    def klaxonner(self):
        print("Tuut Tuuut !")

class Camion(Vehicule):
    def __init__(self, marque, annee, capacite_tonne):
        super().__init__(marque, annee)
        self.capacite_tonne= capacite_tonne
        self.chargement_actuel= 0

    def charger(self, poids):
        if(self.chargement_actuel + poids) <= self.capacite_tonne:
            self.chargement_actuel += poids
            print(f"Chargé :{poids} t")

        else:
            print("Erreur: Trop lourd !")
    
    def decharger(self, poids):
        if poids <= self.chargement_actuel:
            self.chargement_actuel -= poids
            print(f"Déchargé :{poids} t")
        else:
            print("Erreur: Pas assez de chargement à décharger !")

if __name__=="__main__":
    print("-------SIMULATION--------")
    Torento_car= Voiture("Lambourgini", 2024, 2)
    The_Rock_car=  Voiture("Jeep", 2020, 20)
    The_banque_car= Camion("Volvo", 2020, 100)

    Torento_car.accelerer(100)
    Torento_car.avancer(50, 30)

    Torento_car.accelerer(50)
    Torento_car.reculer(50, 60)

    Torento_car.klaxonner()
    The_banque_car.charger(15)
    The_banque_car.charger(10)
