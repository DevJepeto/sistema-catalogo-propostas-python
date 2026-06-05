from lib.utilidades import linha, menu, leiafloat, leiaInt
from lib.arquivo import *

catalogo = 'catalogo.txt'
proposta = 'proposta.txt'

if arquivoExiste(catalogo) == False:
    criarArquivo(catalogo)

while True:
    resposta = menu(['Cadastrar produto', 'Listar catálogo', 'Buscar produto', 'Excluir Produto', 'Gerar proposta Comercial', 'Sair do programa'])
    if resposta == 1:
        codigo = input('Código do produto: ')
        codigo = verificação(catalogo, codigo)
        nome = input('Nome do produto: ')
        valor = leiafloat('Preco unitário do produto: ')
        peso = input('Peso do produto: ')
        cadastrar(catalogo, codigo, nome, valor, peso)

    elif resposta == 2:
        lerArquivo(catalogo)

    elif resposta == 3:
        cod_nome = input('Fale o nome do produto ou o código: ')
        buscarProduto(catalogo, cod_nome)

    elif resposta == 4:
        codigo = input('Informe o código do prooduto que você deseja excluir: ')
        excluirProduto(catalogo, codigo)
    
    elif resposta == 5:
        lista_produtos = []
        responsavel = input('Qual seu nome? ')
        while True:
            codigo_produto = input('Código do produto: ')
            codigo_produto = verificação1(catalogo, codigo_produto)
            qtd_desejada = leiaInt('Quantidade desejada: ')

            nome_produto, preco_produto = buscarProduto1(catalogo, codigo_produto)
            lista_produtos.append([codigo_produto, qtd_desejada, nome_produto, preco_produto])

            pgt = input('Quer continuar? [S/N] ').strip().upper()
            while pgt[0] not in ['S', 'N'] or pgt == '':
                pgt = input('Quer continuar? [S/N] ').strip().upper()
            if pgt == 'N':
                break
        cadastrarProposta(proposta, responsavel, lista_produtos)

    elif resposta == 6:
        print('\nO usuário decidiu encerrar o programa!')
        linha()
        break