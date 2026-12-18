#part 1: create the parent class with shared family traits
class familymember:
    def __init__(self, eye_color, height_cm):
        self.eye_color = eye_color
        self.height_cm = height_cm

    def show_traits(self):
        print("eye color:", self.eye_color)
        print("height (cm):" , self.height_cm)

#part 2: create the child class that inherits from family member
class Kid(familymember):

    #part 3 : give kid its own details, plus the inherited traits
    def __init__ (self,name,age, eye_color, height_cm):
        self.name = name
        self.age = age
        super().__init__(eye_color , height_cm)

    #part 4: override show_traits to add the kid's own details too
    def show_traits(self):
        print("name:", self.name)
        print("age:", self.age)
        super().show_traits()

    #part 5 add a brand new method that only kid has
    def favourite_hobby(self,hobby):
        print(self.name, "loves", hobby)

#part 6: create a kid object with real family trait values
child = Kid ("Maya",10, "brown", 140)

#part 7: call the overriden method and the new method
child.show_traits()
child.favourite_hobby("painting")

#part 8 : check whether kid is really subclass of familymember
print("Is kid a subclass of familymember?", issubclass(Kid, familymember))