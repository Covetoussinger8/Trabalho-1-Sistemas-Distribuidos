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

IP_SERVIDOR = "3.88.99.255"
MATRICULA = "540707"

def printar_ops():
    print('Escolha uma operação:')
    print('1 - Status do servidor')
    print('2 - Timestamp do servidor')
    print('3 - Histórico de uso')
    print('4 - Echo')
    print('5 - Soma')
    print('9 - Logout')

def main():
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
            start_strings()
            return
        case '2':
            return
        case '3':
            return
        case '0':
            return
        case _:
            print("Escolha uma opção válida!")
            time.sleep(2)
            main()
            
    

if __name__ == '__main__':
    main()
