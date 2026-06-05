from lib.utilidades import *
from time import sleep

def arquivoExiste(nome):
    try:
        with open(nome, 'rt') as a:
            return True
    except FileNotFoundError:
        return False
   

def criarArquivo(nome):
    try:
        with open(nome, 'wt+', encoding="utf-8") as a:
            print('Arquivo criado com sucesso')
    except Exception as erro:
        print(f'ERRO: Não foi possível realizar a operação. Causa: {erro.__class__.__name__}')


def cadastrar(arq, codigo, nome, valor, tamanho):
    try:
        with open(arq, 'at', encoding="utf-8") as a:
            a.write(f'{codigo};{nome};{valor};{tamanho}\n')
            print(f'O produto {nome} foi adicionado com sucesso!')
    except Exception as erro:
        print(f'ERRO: Não foi possível realizar a operação. Causa: {erro.__class__.__name__}')


def cadastrarProposta(arq, responsavel, lista_produtos):
    try:
        with open(arq, 'wt', encoding="utf-8") as arquivo:
            for dado in lista_produtos:
                arquivo.write(f'{dado[0]};{dado[2]};{dado[1]};{dado[3]}\n')
                
        with open(arq, 'rt', encoding="utf-8") as a:
            print('=' * 60)
            print(f'{"NOME DA EMPRESA!".center(60)}')
            print(f'{responsavel.center(60)}')
            print('=' * 60)
            print(f'{"CÓDIGO":<8}| {"PRODUTO":<24}| {"QTD":<10}| {"V. UN":<10}| {"TOTAL ITEM":<8}')
            linha()
            soma_total = 0
            for dado in a:
                itens = dado.split(';')
                itens[3] = itens[3].strip()
                preco = float(itens[3])
                qtd = int(itens[2])
                total = preco * qtd
                soma_total += total
                print(f'{itens[0]:<8}| {itens[1]:<24}| {qtd:<10}| {f"R${preco:<8.2f}"}| {f"R${total:<8.2f}"}')
            linha()
            print(f'VALOR TOTAL DA PROPOSTA: R${soma_total:.2f}')
    except Exception as erro:
        print(f'Ocorreu um erro de {erro.__class__.__name__}')


def verificação(arq, codigo):
    try:
        lista_cod = []
        with open(arq, 'rt', encoding="utf-8") as arquivo:
            for dado in arquivo:
                itens = dado.split(';')
                lista_cod.append(itens[0])
    except FileNotFoundError:
        pass
    while True:
        if codigo in lista_cod:
            codigo = input('ERRO! Código já existe! Digite um novo: ')
        elif len(codigo) > 5:
            codigo = input('ERRO! Máximo de 5 caracteres: ')
        else:
            return codigo

def verificação1(arq, codigo):
    try:
        lista_cod = []
        with open(arq, 'rt', encoding="utf-8") as arquivo:
            for dado in arquivo:
                itens = dado.split(';')
                lista_cod.append(itens[0])
    except FileNotFoundError:
        pass
    while codigo not in lista_cod:
        codigo = input('ERRO! O código que você digitou não existe, digite um código válido: ')
    return codigo


def lerArquivo(nome):
    try:
        print('')
        with open(nome, 'rt', encoding="utf-8") as a:
            titulo('PRODUTOS CADASTRADOS')
            print(f'{"CÓDIGO":<8}{"DESCRIÇÃO":<36}{"VALOR":<10}{"PESO":<6}')
            linha()
            for dado in a:
                dado = dado.split(';')
                dado[3] = dado[3].strip()
                print(f'{dado[0]:<8}{dado[1]:<36}{f"R${dado[2]:<10}"}{dado[3]:<6}')
    except FileNotFoundError:
        print('ERRO: Arquivo não encontrado!')


def buscarProduto(arq, cod_nome):
    titulo('Produto Desejado')
    try:
        achou = False
        with open(arq, 'rt', encoding="utf-8") as arquivo:
            for dado in arquivo:
                itens = dado.split(';')
                itens[3] = itens[3].strip()
                if cod_nome == itens[0] or cod_nome.lower() in itens[1].lower():
                    achou = True
                    print(f'{itens[0]:<8}{itens[1]:<36}{f"R${itens[2]:<10}"}{itens[3]:<6}')
            if achou == False:
                print('Esse produto não está no catálogo')
        linha()
    except FileNotFoundError:
        print('ERRO: Arquivo não encontrado!')


def buscarProduto1(arq, cod_nome):
    try:
        nome_produto = ""
        preco_produto = 0
        achou = False
        with open(arq, 'rt', encoding="utf-8") as arquivo:
            for dado in arquivo:
                itens = dado.split(';')
                itens[3] = itens[3].strip()
                if cod_nome == itens[0]:
                    achou = True
                    print(f'Produto {itens[1]} {itens[3]} adicionado com sucesso!')
                    nome_produto = itens[1]
                    preco_produto = itens[2]
            if achou == False:
                print('Esse produto não está no catálogo')
        linha()
        return nome_produto, preco_produto
    except FileNotFoundError:
        print('ERRO: Arquivo não encontrado!')


def excluirProduto(arq, codigo):
    try:
        achou = False
        copia = []
        with open(arq, 'rt', encoding="utf-8") as arquivo:
            for dado in arquivo:
                itens = dado.split(';')
                copia.append(itens[:]) #Fazendo a cópia do catálogo

        cont = 0
        for dado in copia:
            if codigo == dado[0]:
                achou = True
                copia.pop(cont)
                break
            cont += 1

        with open(arq, 'w', encoding="utf-8") as arquivo:
            for dado in copia:
                arquivo.write(f'{dado[0]};{dado[1]};{dado[2]};{dado[3]}')
                    
    except Exception as erro:
        print(f'O problema encontrado foi {erro.__class__.__name__}')
    if achou:
        print(f'O produto cujo o código é {codigo} foi excluído com sucesso!')
    else:
        print('O código que você escreveu não está no catálogo')