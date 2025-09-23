# bibliotecas
import json
import os

# lista
livros = []
# diretorio
with open(fr'banco.json','r') as f:
    # adiciona oque esta no json a lista
    livros = json.load(f)

# loop
while True:
    # tratar erros
    try:
        # função de cadastro de livro na lista
        def cadastrar_livro():
            # variaveis globais
            global livros, livro

            # usurio informa o nome do livro
            livro = input('informe o nome do livro: ').strip().title()

            # adiciona o livro a lista livros
            livros.append(livro)

            # diretorio
            with open(fr'banco.json','w') as f:
                # salva a lista livros no json
                json.dump(livros,f)

            # informa que o livro foi cadastrado
            print('Livro cadastrado com sucesso')
            input('Prssione ENTER para continuar')

        # fução de trocar um livro pelo outro
        def atualizar_livro():
            # mostra os livros quem tem
            print(livros)

            # usuario informa a posição do livro que quer trocar
            livro_escolhido = int(input('Digite a posição do livro que você quer trocar: '))

            # usuario informa o livro que quer adicionar
            livro_de_troca = input('Digite o livro que quer adicionar: ')

            # vai trocar o livro_escolhido pelo livro_de_troca da lista livros
            livros[livro_escolhido-1] = livro_de_troca

            # diretorio
            with open(fr'banco.json','w') as f:
                # salva a lista livros no json
                json.dump(livros,f)

            # informa que o livro foi alterado
            print('Livro alterado com sucesso!')
            input('Prssione ENTER para continuar')

        # função de mostrar os livro da lista livros
        def listar_livro():
            # variavel global
            global livros

            # mostra o livros cadastrados
            print(livros)
            input('Prssione ENTER para continuar')

        # função que exclui livro da lista livros
        def excluir_livro():
            # variavel global
            global livros
            
            # mostra os livro da lista livros
            print(livros)

            # usuario escolhe a posição do livro que quer excluir
            excluido = int(input('Escolha o numero do livro que você quer excluir: '))

            # exclui o livro da lista de livros
            del livros[excluido-1]

            # diretorio
            with open(fr'banco.json','w') as f:
                # salva a lista livros dentro do arquivo json
                json.dump(livros,f)

            # informa que o livro foi excluido
            print('Livro excluido com sucesso!')
            input('Prssione ENTER para continuar')

        # função de menu
        def menu():
            # menu
            print(30*'-','MENU DE GERENCIAMENTO DE LIVROS',30*'-')
            print('1 - Cadastrar livro')
            print('2 - Atualizar livro')
            print('3 - Listar livro')
            print('4 - Excluir livro')
            print('5 - Sair')

        # codigo para limpar o cmd antes de começar
        os.system('cls' if os.name == 'nt' else 'clear')
        
        #chama a função menu
        menu()

        # usuario esccolhe
        escolha = input('Escolha uma opção: ')

        # possiveis escolhas
        match escolha:
            case '1':
                cadastrar_livro()

            case '2':
                atualizar_livro()

            case '3':
                listar_livro()

            case '4':
                excluir_livro()

            case '5':
                print('Saindo...')
                break
    
    # se o codigo quebrar
    except Exception as e:
        # informa o erro
        print(f'Error: {e}')
        continue