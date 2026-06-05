from time import sleep

def titulo(msg):
    print('\033[31m')
    linha()
    print(f'\033[1;34m{msg.center(60)}\033[0;31m')
    linha()
    print('\033[0;m')


def linha():
    print(60 * '-')


def leiaInt(msg):
    while True:
        try:
            n = int(input(msg))
            sleep(0.5)
            return n
        
        except (ValueError, TypeError):
            sleep(0.5)
            print('\033[31mERRO: por favor, digite um número inteiro válido\033[m')
            sleep(0.5)

        except KeyboardInterrupt:
            print('O usuário preferiu não digitar um número')
            return 0


def leiafloat(msg):
    while True:
        try:
            n = float(input(msg).replace(',', '.').strip())
            sleep(0.5)
            return n
        except (ValueError):
            sleep(0.5)
            print('ERRO: por favor, digite um valor válido')
            sleep(0.5)

        except KeyboardInterrupt:
            print('\nO usuário preferiu não digitar esse número')
            return 0


def menu(lista_opcoes):
    titulo('MENU PRINCIPAL')
    c = 1
    for item in lista_opcoes:
        print(f'\033[33m{c} - \033[34m{item}\033[m')
        c += 1
    linha()
    
    while True:
        opcao = leiaInt('\033[33mQual opção você deseja escolher? \033[m')
        if 1 <= opcao <= len(lista_opcoes):
            return opcao
        else:
            print('ERRO! Essa opção não está disponível')