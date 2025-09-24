class Animal:
    def __init__(self, name):
        self.name = name
        self.num_eyes = 2
    def breathe(self):
        print("Inhale; exhale.")

class Fish(Animal):
    def __init__(self, name):
        super().__init__(name)

    def swim(self):
        print("Swimming...")

    def breathe(self):
        super().breathe()
        print("(Underwater)")

nemo = Fish("Nemo")
nemo.swim()
nemo.breathe()