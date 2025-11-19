'''
Universidade Federal do Ceará
Aluno: Leonardo Monteiro de Sousa
Matrícula: 540707
Disciplina de Sistemas Distribuídos

Trabalho 1
'''

import time
import datetime
from cliente_strings.cliente_strings import start_strings
from cliente_json.cliente_json import start_json
from assets.servidor import gerar_sessao


def main():
    conexao = gerar_sessao()

    print("Trabalho 1 - Sistemas Distribuídos")
    print("Escolha o protocolo de comunicação:")
    print("1 - Strings")
    print("2 - JSON")
    print("3 - Protobuf")
    print("0 - Sair")

    resposta = input()
    timestamp = time.time()
    tempo = datetime.datetime.fromtimestamp(timestamp).strftime('%Y-%m-%dT%H:%M:%S')

    match resposta:
        case '1':
            start_strings(conexao)
            return
        case '2':
            start_json(conexao)
            return
        case '3':
            print("Protocolo Protobuf ainda não implementado")
            return
        case '0':
            return
        case _:
            print("Escolha uma opção válida!")
            time.sleep(2)
            main()
            
    

if __name__ == '__main__':
    main()