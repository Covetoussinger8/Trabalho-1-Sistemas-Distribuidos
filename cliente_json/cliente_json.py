from assets.servidor import (
    ARQUIVOS_TOKEN,
    PORTAS,
    IP_SERVIDOR,
    enviar_mensagem,
    validar_token
)
from assets.cliente_utils import (
    inicializar_cliente, 
    exibir_menu_operacoes,
    ler_opcao_usuario,
    pausar
)
from datetime import datetime
import json


TIPO_PROTOCOLO = 'json'
CAMINHO_TOKEN = ARQUIVOS_TOKEN[TIPO_PROTOCOLO]


def start_json(sessao):
    sessao.connect((IP_SERVIDOR, PORTAS[TIPO_PROTOCOLO]))
    token = inicializar_cliente(sessao, TIPO_PROTOCOLO, PORTAS[TIPO_PROTOCOLO], CAMINHO_TOKEN, validar_token)
    
    print("\n")
    print("Cliente conectado - Protocolo JSON")
    print("\n")
    
    while True:
        exibir_menu_operacoes()
        
        escolha = ler_opcao_usuario()
        
        horario_atual = datetime.now().strftime('%Y-%m-%dT%H:%M:%S')

        match escolha:
            case 1:  # Verificar status do servidor
                requisicao = {
                    'tipo': 'operacao',
                    'token': token,
                    'operacao': 'status',
                    'timestamp': horario_atual
                }
                
            case 2:  # Pegar timestamp do servidor
                requisicao = {
                    'tipo': 'operacao',
                    'token': token,
                    'operacao': 'timestamp',
                    'timestamp': horario_atual
                }
                
            case 3:  # Ver historico de uso
                requisicao = {
                    'tipo': 'operacao',
                    'token': token,
                    'operacao': 'historico',
                    'timestamp': horario_atual
                }
                
            case 4:  # Testar echo
                texto_echo = input('Digite a mensagem para Echo: ')
                requisicao = {
                    'tipo': 'operacao',
                    'token': token,
                    'operacao': 'echo',
                    'parametros': {
                        'mensagem': texto_echo
                    },
                    'timestamp': horario_atual
                }
                
            case 5:  # Soma
                while True:
                    try:
                        entrada = input('Coloca os numeros separados por virgula (tipo: 1,2,3): ')

                        numeros_validos = [int(x.strip()) for x in entrada.split(',')]
                        
                        numeros_str = ",".join(map(str, numeros_validos))

                        requisicao = {
                            'tipo': 'operacao',
                            'token': token,
                            'operacao': 'soma',
                            'parametros': {
                                'numeros': numeros_validos
                            },
                            'timestamp': horario_atual
                        }

                        break
                    except ValueError:
                        print('Erro: Digite somente números inteiros separados por vírgula.')
            
            case 9:  # Logout
                requisicao = {
                    'tipo': 'logout',
                    'token': token,
                    'timestamp': horario_atual
                }
        
        resultado = json.loads(enviar_mensagem(sessao, json.dumps(requisicao)))
        print(f"\nO servidor retornou: {resultado}")
        

        if escolha == 9:
            if resultado.get("sucesso"):
                print(f"Logout realizado com sucesso!")
                pausar()
            else:
                print(f"Erro ao tentar realizar logout!")
                pausar()
            break

        pausar()