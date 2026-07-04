class Vehicule:
    def __init__(self, name, max_speed, mileage):
        self.name = name
        self.max_speed = max_speed
        self.mileage = mileage

# Création d’un objet
vehicule1 = Vehicule("Tesla Model S", 250, 18)

# Affichage
print(f"Nom du véhicule : {vehicule1.name}, "
      f"Vitesse : {vehicule1.max_speed}, "
      f"Kilométrage : {vehicule1.mileage}")
