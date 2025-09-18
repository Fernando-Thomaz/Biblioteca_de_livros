import json
import os

livros = []

while True:
    try:
        # função
        def cadastrar_livro():
            global livros, livro
            livro = input('informe o nome do livro: ').strip().title()
            livros.append(livro)
            with open(fr'banco.json','w') as f:
                json.dump(livros,f)
            print('Livro cadastrado com sucesso')
            input('Prssione ENTER para continuar')

        def atualizar_livro():
            print(livros)
            livro_escolhido = int(input('Digite a posição do livro que você quer trocar: '))
            livro_de_troca = input('Digite o livro que quer adicionar: ')
            livros[livro_escolhido-1] = livro_de_troca
            with open(fr'banco.json','w') as f:
                json.dump(livros,f)
            print('Livro alterado com sucesso!')
            input('Prssione ENTER para continuar')

        def listar_livro():
            global livros
            with open(fr'banco.json','r') as f:
                livros = json.load(f)
            print(livros)
            input('Prssione ENTER para continuar')

        def excluir_livro():
            global livros
            print(livros)
            excluido = int(input('Escolha o numero do livro que você quer excluir: '))
            del livros[excluido-1]
            with open(fr'banco.json','w') as f:
                json.dump(livros,f)
            print('Livro excluido com sucesso!')
            input('Prssione ENTER para continuar')

        def menu():
            # menu
            print(30*'-','MENU DE GERENCIAMENTO DE LIVROS',30*'-')
            print('1 - Cadastrar livro')
            print('2 - Atualizar livro')
            print('3 - Listar livro')
            print('4 - Excluir livro')
            print('5 - Sair')

        os.system('cls' if os.name == 'nt' else 'clear')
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
    
    except Exception as e:
        print(f'Error: {e}')
        continue