from pathlib import Path
from assets.servidor import mandar_mensagem, fazer_login

PORTA_SERVICO = 8080
TIPO_PROTOCOLO = 1  # strings

def obter_token():
    """LÊ o token salvo no arquivo"""
    try:
        with open('cliente_strings/token.txt', 'r') as arq:
            return arq.read().strip()
    except FileNotFoundError:
        return None

def transmitir_msg(msg):
    """Manda a mensagem para o servidor e retorna o que ele respondeu"""
    retorno = mandar_mensagem(TIPO_PROTOCOLO, msg, PORTA_SERVICO)
    print(f"O servidor retornou: {retorno}")
    return retorno

def checar_token(token):
    """Checa se o token ainda é valido no servidor"""
    requisicao = f'OP|token={token}|operacao=status|FIM'
    resultado = transmitir_msg(requisicao)
    
    if resultado.startswith('ERROR'):
        return False
    return True

def start_strings():
    """Executa o programa de cliente de strings"""
    token = obter_token()
    
    if token is None or not checar_token(token):
        print("Fazendo autenticacao no servidor...")
        fazer_login(TIPO_PROTOCOLO, PORTA_SERVICO)
        token = obter_token()
    
    print("\n")
    print("Cliente conectado - Protocolo String")
    print("\n")
    
    while True:
        print('\nOperações disponíveis:')
        print('1 - Verificar status do servidor')
        print('2 - Pegar timestamp do servidor')
        print('3 - Ver historico de uso')
        print('4 - Testar echo')
        print('5 - Fazer soma')
        print('9 - Fazer logout')
        print('\n')
        
        try:
            escolha = int(input('Digite uma opção: '))
        except ValueError:
            print('\nErro: digite um numero válido')
            input('Aperte ENTER pra continuar...')
            continue
        
        if escolha not in (1, 2, 3, 4, 5, 9):
            print('\nOpcao invalida, escolha algo do menu')
            input('Aperte ENTER pra continuar...')
            continue
        
        match escolha:
            case 1:  # Verificar status do servidor'
                requisicao = f'OP|token={token}|operacao=status|FIM'
                transmitir_msg(requisicao)
                
            case 2:  # Pegar timestamp do servidor
                requisicao = f'OP|token={token}|operacao=timestamp|FIM'
                transmitir_msg(requisicao)
                
            case 3:  # Ver historico de uso
                requisicao = f'OP|token={token}|operacao=historico|FIM'
                transmitir_msg(requisicao)
                
            case 4:  # Testar rcho
                texto_usuario = input('Escreve a mensagem pro echo: ')
                requisicao = f'OP|token={token}|operacao=echo|texto={texto_usuario}|FIM'
                transmitir_msg(requisicao)
                
            case 5:  # Soma
                try:
                    primeiro = int(input('Primeiro numero: '))
                    segundo = int(input('Segundo numero: '))
                    requisicao = f'OP|token={token}|operacao=soma|n1={primeiro}|n2={segundo}|FIM'
                    transmitir_msg(requisicao)
                except ValueError:
                    print('Erro: tem que ser numero inteiro')
            
            case 9:  # Logout
                requisicao = f'OP|token={token}|operacao=logout|FIM'
                transmitir_msg(requisicao)
                print('\nLogout feito com sucesso')
                input('Aperte ENTER pra continuar...')
                break
        
        if escolha != 9:
            input('\nAperte ENTER pra continuar...')
