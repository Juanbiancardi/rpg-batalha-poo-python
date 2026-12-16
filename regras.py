import random

class Regra():        


    def dados(self):
        result_dado = random.randint(1, 6)
        return result_dado



    def descontador_vida(self, alvo, dano: float):
        alvo.vida = max(0.0, alvo.vida - dano)
        return alvo.vida


    def verificar_vencedor(self, jogador, maquina):
        if maquina.vida <= 0:
            return 'jogador'
        if jogador.vida <= 0:
            return 'maquina'
        return None


