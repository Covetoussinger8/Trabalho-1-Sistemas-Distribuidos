from pathlib import Path
from assets.servidor import (
    ARQUIVOS_TOKEN,
    PORTAS,
    IP_SERVIDOR,
    enviar_mensagem,
    validar_token
)
from assets.cliente_utils import (
    ler_arquivo_token, 
    inicializar_cliente, 
    exibir_menu_operacoes,
    ler_opcao_usuario,
    validar_opcao,
    pausar,
    mostrar_erro_opcao_invalida,
    mostrar_erro_entrada_invalida
)

TIPO_PROTOCOLO = 'strings'
CAMINHO_TOKEN = ARQUIVOS_TOKEN[TIPO_PROTOCOLO]


def start_strings(sessao):
    sessao.connect((IP_SERVIDOR, PORTAS[TIPO_PROTOCOLO]))
    token = inicializar_cliente(sessao, TIPO_PROTOCOLO, PORTAS[TIPO_PROTOCOLO], CAMINHO_TOKEN, validar_token)
    
    print("\n")
    print("Cliente conectado - Protocolo String")
    print("\n")
    
    while True:
        exibir_menu_operacoes()
        
        escolha = ler_opcao_usuario()
        
        match escolha:
            case 1:  # Verificar status do servidor
                requisicao = f'OP|token={token}|operacao=status|FIM'
                resultado = enviar_mensagem(sessao, requisicao, IP_SERVIDOR)
                print(f"O servidor retornou: {resultado}")
                
            case 2:  # Pegar timestamp do servidor
                requisicao = f'OP|token={token}|operacao=timestamp|FIM'
                resultado = enviar_mensagem(sessao, requisicao, IP_SERVIDOR)
                print(f"O servidor retornou: {resultado}")
                
            case 3:  # Ver historico de uso
                requisicao = f'OP|token={token}|operacao=historico|FIM'
                resultado = enviar_mensagem(sessao, requisicao, IP_SERVIDOR)
                print(f"O servidor retornou: {resultado}")
                
            case 4:  # Testar echo
                texto_usuario = input('Escreva uma mensagem: ')
                requisicao = f'OP|token={token}|operacao=echo|mensagem={texto_usuario}|FIM'
                resultado = enviar_mensagem(sessao, requisicao, IP_SERVIDOR)
                print(f"O servidor retornou: {resultado}")
                
            case 5:  # Soma
                try:
                    entrada = input('Digite os números separados por vírgula (ex: 10,20,30): ')
                    
                    numeros_validos = [int(x.strip()) for x in entrada.split(',')]
                    
                    numeros_str = ",".join(map(str, numeros_validos))
                    
                    requisicao = f'OP|token={token}|operacao=soma|numeros={numeros_str}|FIM'
                    resultado = enviar_mensagem(sessao, requisicao, IP_SERVIDOR)
                    print(f"O servidor retornou: {resultado}")
                except ValueError:
                    print('Erro: Digite somente números inteiros separados por vírgula.')
            
            case 9:  # Logout
                requisicao = f'LOGOUT|token={token}|FIM'
                resultado = enviar_mensagem(sessao, requisicao, IP_SERVIDOR)
                print(f"O servidor retornou: {resultado}")
                print('\nLogout feito com sucesso')
                pausar()
                break
        
        if escolha != 9:
            pausar()