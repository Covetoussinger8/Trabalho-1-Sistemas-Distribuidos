from pathlib import Path
from assets.servidor import (
    ARQUIVOS_TOKEN,
    PORTAS,
    enviar_mensagem,
    validar_token
)
from assets.cliente_utils import (
    ler_arquivo_token,
    inicializar_cliente
)
import json
import datetime

TIPO_PROTOCOLO = 'json'
CAMINHO_TOKEN = ARQUIVOS_TOKEN[TIPO_PROTOCOLO]


def mostrar_menu_json():
    """Exibe o menu com estilo diferente"""
    print('\nO que voce quer fazer:')
    print('1 - Checar status do servidor')
    print('2 - Buscar timestamp do servidor')
    print('3 - Visualizar historico')
    print('4 - Teste de echo')
    print('5 - Calcular soma')
    print('9 - Sair (logout)')
    print()


def start_json():
    """Roda o cliente que usa JSON"""
    # Usa a função comum pra inicializar
    token_guardado = inicializar_cliente(PROTOCOLO_JSON, PORTA_JSON, CAMINHO_TOKEN, validar_token)
    
    print("\n")
    print("Conectado no servidor - Usando protocolo JSON")
    print("\n")
    
    # Loop principal do menu
    while True:
        mostrar_menu_json()
        
        try:
            opcao_escolhida = int(input('Escolha uma opcao: '))
        except ValueError:
            print('\nPor favor digite um numero valido')
            input('Pressione ENTER...')
            continue
        
        # Valida se a opcao existe
        if opcao_escolhida not in (1, 2, 3, 4, 5, 9):
            print('\nEssa opcao nao existe, escolha outra')
            input('Pressione ENTER...')
            continue
        
        # Monta o timestamp atual
        horario_atual = datetime.datetime.now().strftime('%Y-%m-%dT%H:%M:%S')
        
        match opcao_escolhida:
            case 1:  # Status
                payload = {
                    'tipo': 'operacao',
                    'token': token_guardado,
                    'operacao': 'status',
                    'timestamp': horario_atual
                }
                msg_json = json.dumps(payload)
                enviar_para_servidor(msg_json)
                
            case 2:  # Timestamp
                payload = {
                    'tipo': 'operacao',
                    'token': token_guardado,
                    'operacao': 'timestamp',
                    'timestamp': horario_atual
                }
                msg_json = json.dumps(payload)
                enviar_para_servidor(msg_json)
                
            case 3:  # Historico
                payload = {
                    'tipo': 'operacao',
                    'token': token_guardado,
                    'operacao': 'historico',
                    'timestamp': horario_atual
                }
                msg_json = json.dumps(payload)
                enviar_para_servidor(msg_json)
                
            case 4:  # Echo
                mensagem_usuario = input('Digite a mensagem pra testar: ')
                payload = {
                    'tipo': 'operacao',
                    'token': token_guardado,
                    'operacao': 'echo',
                    'parametros': {
                        'mensagem': mensagem_usuario
                    },
                    'timestamp': horario_atual
                }
                msg_json = json.dumps(payload)
                enviar_para_servidor(msg_json)
                
            case 5:  # Soma
                try:
                    entrada_numeros = input('Coloca os numeros separados por virgula (tipo: 1,2,3): ')
                    lista_numeros = [int(numero.strip()) for numero in entrada_numeros.split(',')]
                    payload = {
                        'tipo': 'operacao',
                        'token': token_guardado,
                        'operacao': 'soma',
                        'parametros': {
                            'numeros': lista_numeros
                        },
                        'timestamp': horario_atual
                    }
                    msg_json = json.dumps(payload)
                    enviar_para_servidor(msg_json)
                except ValueError:
                    print('Deu ruim: precisa ser numeros inteiros separados por virgula')
            
            case 9:  # Logout
                payload = {
                    'tipo': 'logout',
                    'token': token_guardado,
                    'timestamp': horario_atual
                }
                msg_json = json.dumps(payload)
                enviar_para_servidor(msg_json)
                print('\nSaindo do sistema...')
                input('Pressione ENTER...')
                break
        
        # Pausa entre operacoes
        if opcao_escolhida != 9:
            input('\nPressione ENTER pra continuar...')