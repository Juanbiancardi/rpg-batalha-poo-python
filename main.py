import random
from entidades import Arqueiro, Guerreiro, Mago
from regras import Regra


print("""
==================================================
          BEM-VINDO AO RPG DE POO!
==================================================
Como funciona o jogo:
- A batalha acontece por rodadas alternadas (você e a máquina).
- Cada classe possui seus próprios pontos de Vida e um Multiplicador.
- Na hora do ataque, um dado é lançado e o valor sorteado é 
  multiplicado pelo seu Multiplicador para definir o dano causado.
- Vence quem zerar a vida do oponente primeiro!
==================================================
""")
print('\n Escolha as seguintes opções: \n1-Mago (Vida:150, Multiplicador: 34x) \n2-Guerreiro (Vida:200, Multiplicador: 9x)\n3-Arqueiro (Vida:180, Multiplicador: 15x)')





#escolha do jogador
while True:
    jogador = (input('Faça sua escolha:'))

    if jogador == "1":
        jogador = Mago()
        break
    elif jogador == "2":
        jogador = Guerreiro()
        break
    elif jogador == "3":
        jogador = Arqueiro()
        break
    else:
        print('\nEssa opção é inválida! digite um desses três valores: \n1-Mago \n2-Guerreiro \n3-Arqueiro')


#escolha do bot
bot = random.randint(1,3)
if bot == 1:
    bot = Mago()
elif bot == 2:
    bot = Guerreiro()
else:
    bot = Arqueiro()


#imprime a minha escolha e a da maquina
print(f"\nVocê escolheu {type(jogador).__name__} (Vida: {jogador.vida} Multiplicador: {jogador.multiplicador})")
print(f"\nA máquina escolheu {type(bot).__name__} (Vida: {bot.vida} multiplicador{bot.multiplicador})")

print("\n==================================================")
print("          O COMBATE VAI COMEÇAR!                  ")
print("==================================================")




while bot.vida or jogador.vida != 0:
    #meu ataque
    while True:
        acao = input("Sua vez! Digite 'A' para atacar: ").strip().upper()
        if acao == "A":
            vida_bot = Regra().descontador_vida(bot, jogador.atacar())
            print(f'A vida do seu oponente agora é de {vida_bot}')
            break
        else:
            print('Você deve digitar "A" para atacar!')




    #verfica se alguem ganhou

    if Regra().verificar_vencedor(jogador, bot) == 'jogador':
        print("Parabéns, voce ganhou")
        break
    elif Regra().verificar_vencedor(jogador, bot) == 'jogador':
        print("Voce foi derrotado! A maquina ganhou")
        break






    #ataque do bot
    print("\nAgora é a vez de seu oponente atacar!!")

    vida_jogador = Regra().descontador_vida(jogador, bot.atacar())
    print(f"Sua vida agora é de {vida_jogador}")
     


    #verfica se alguem ganhou

    if Regra().verificar_vencedor(jogador, bot) == 'jogador':
        print("Parabéns, voce ganhou")
        break
    elif Regra().verificar_vencedor(jogador, bot) == 'maquina':
        print("Voce foi derrotado! A maquina ganhou")
        break
    else:
        print('\nNenhum vencedor essa rodada')
    