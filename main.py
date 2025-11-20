'''
Universidade Federal do Ceará
Aluno: Leonardo Monteiro de Sousa
Matrícula: 540707
Disciplina de Sistemas Distribuídos

Trabalho 1
'''

from cliente_strings.cliente_strings import start_strings
from cliente_json.cliente_json import start_json
from cliente_protobuf.cliente_protobuf import start_protobuf
from assets.servidor import gerar_sessao
from assets.cliente_utils import pausar


def main():
    conexao = gerar_sessao()

    print("Trabalho 1 - Sistemas Distribuídos")
    print("Escolha o protocolo de comunicação:")
    print("1 - Strings")
    print("2 - JSON")
    print("3 - Protobuf")
    print("0 - Sair")

    resposta = input()


    match resposta:
        case '1':
            start_strings(conexao)
        case '2':
            start_json(conexao)
        case '3':
            start_protobuf(conexao)
        case '0':
            print(f"Encerrando programa...")
            return
        case _:
            print("Escolha uma opção válida!")
            pausar()
            main()
            
    

if __name__ == '__main__':
    main()