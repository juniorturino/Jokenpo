import random

def resultado(user, computador):
    if computador == user:
        return "Vocês Empataram"
    
    elif computador == 0 and user == 2:
        return "Você perdeu, pois a pedra quebra a tesoura"
    
    elif computador == 2 and user == 1:
        return "Você perdeu, pois a tesoura corta o papel"
    
    elif computador == 1 and user == 0:
        return "Você perdeu, pois o papel enrola a pedra"
    
    else:
        return "Parabéns, você venceu"

def game(user):
    if not user.isdigit():
        return "Digite uma opção válida"
    
    user = int(user)
    if not user in range(0, 3):
        return "Valor incorreto. Informe um número entre 0 e 2"
    
    computador = random.randint(0, 2)    

    print(f"Você escolheu: {user}")
    print(f"Computador escolheu: {computador}")

    return resultado(user, computador)
    return jogar_novamente()


user = input("Qual é a sua escolha? [0: Pedra, 1: Papel, 2: Tesoura]")

print(game(user))