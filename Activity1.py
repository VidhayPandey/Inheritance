class FamilyMember:

    def __init__(self,eye_color,height_ft,hair_color):
        self.eye_color = eye_color
        self.height_ft = height_ft
        self.hair_color = hair_color

    def show_traits(self):
        print("Eye Color: ",self.eye_color)
        print("Hair Color: ",self.hair_color)
        print("Height: ",self.height_ft)


class Child(FamilyMember):


    def __init__(self,name,age,eye_color, height_ft, hair_color):
        self.name = name
        self.age = age
        super().__init__(eye_color, height_ft, hair_color)

    def show_traits(self):
        print("\nName: ",self.name)
        print("Age: ",self.age)
        super().show_traits()

    def hobby(self,favourite_hobby):
        print(self.name," likes to ",favourite_hobby)

child1 = Child("Vidhay",11,"brown",5,"Blackish Brown")
child2 = Child("Anika",9,"brown",4.7,"Black")


child1.show_traits()
child1.hobby("Reading")

child2.show_traits()
child2.hobby("Playing")


print("Is child a member of class Family Member? ",issubclass(Child,FamilyMember),"\n")