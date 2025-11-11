import random
class Jatekos:
    def __init__(self, nev, hely):
        self.nev = nev
        self.hely = hely
        self.eletpont = 3+ random.randint(1, 6)

    def set_hely(self):
        self.hely=random.randint(0,2)

    def set_eletpont(self,ertek):
        self.eletpont= self.eletpont-ertek
        if self.eletpont < 0:
            self.eletpont = 0