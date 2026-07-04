class Student:
    def __init__(self, name, grades):
        self.name = name
        self.grades = grades

    def average(self):
        return sum(self.grades) / len(self.grades)


# Données d'entrée
s1 = Student("Alice", [85, 90, 78, 92, 88])

# Résultat
print(f"Moyenne d'Alice : {s1.average():.1f}")
