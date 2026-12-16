# RPG de Batalha em POO

Projeto desenvolvido em Python com o objetivo de solidificar conhecimentos em Programação Orientada a Objetos (POO) e modularização. A mecânica de combate é simples de propósito, mas o código aborda conceitos importantes de programação. O jogo roda no próprio terminal.

## Como jogar

1. Escolha uma classe: Mago, Guerreiro ou Arqueiro.
2. A máquina sorteia o oponente.
3. A batalha acontece em rodadas alternadas: a cada ataque, um dado de 1 a 6 é lançado e multiplicado pelo multiplicador da classe para definir o dano.
4. Vence quem zerar a vida do oponente primeiro.

## Personagens

| Classe    | Vida | Multiplicador |
|-----------|------|---------------|
| Mago      | 150  | 34x           |
| Guerreiro | 200  | 9x            |
| Arqueiro  | 180  | 15x           |

## Como executar

É necessário ter o Python 3 instalado. O projeto não usa bibliotecas externas.

    python main.py

## Estrutura do projeto

- `entidades.py`: classe abstrata `Personagem` e as subclasses `Mago`, `Guerreiro` e `Arqueiro`.
- `regras.py`: lançamento do dado, desconto de vida e verificação do vencedor.
- `main.py`: menu, escolha dos personagens e controle das rodadas.

## Conceitos praticados

- Classes abstratas (`ABC` e `@abstractmethod`)
- Herança e `super()`
- Polimorfismo (cada personagem implementa o próprio `atacar`)
- Separação do código em módulos

## Próximas melhorias

- Dado para decidir quem começa
- Ataques com comportamentos diferentes por classe
