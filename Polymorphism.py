#Polymorphism

class Bird:
    def sound(self):
        print("Bird sound")

class Sparrow(Bird):
    def sound(self):
        print("Chirp Chirp")

s = Sparrow()
s.sound()