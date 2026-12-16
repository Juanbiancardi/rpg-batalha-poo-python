from abc import ABC, abstractmethod
from regras import Regra

class Personagem(ABC):


    def __init__(self, vida, multiplicador):
        self.vida = vida
        self.multiplicador = multiplicador

    @abstractmethod
    def atacar(self):
        pass 



class Guerreiro(Personagem):
    def __init__(self):
        super().__init__(200, 9.0)

    def atacar(self):
        ataque = self.multiplicador * Regra().dados()
        return ataque


class Arqueiro(Personagem):
    def __init__(self):
        super().__init__(180, 15.0)

    def atacar(self):
        ataque = self.multiplicador * Regra().dados()
        return ataque

class Mago(Personagem):
    def __init__(self):
        super().__init__(150, 34.0)

    def atacar(self):
            ataque = self.multiplicador * Regra().dados()
            return ataque
 
