class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width

    def perimeter(self):
        return 2 * (self.length + self.width)


# Création d'un rectangle
rect = Rectangle(10, 4)

# Calculs
aire = rect.area()
perimetre = rect.perimeter()

print(f"Aire = {aire}")
print(f"Périmètre = {perimetre}")
