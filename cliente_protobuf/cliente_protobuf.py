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
import cliente_protobuf.sd_protocol_pb2 as pb

TIPO_PROTOCOLO = 'protobuf'
CAMINHO_TOKEN = ARQUIVOS_TOKEN[TIPO_PROTOCOLO]


def start_protobuf(sessao):
    sessao.connect((IP_SERVIDOR, PORTAS[TIPO_PROTOCOLO]))
    token = inicializar_cliente(sessao, TIPO_PROTOCOLO, PORTAS[TIPO_PROTOCOLO], CAMINHO_TOKEN, validar_token)
    
    print("\n")
    print("Cliente conectado - Protocolo Protobuf")
    print("\n")
    
    while True:
        exibir_menu_operacoes()
        
        escolha = ler_opcao_usuario()

        requisicao = pb.Requisicao()
        
        match escolha:
            case 1:  # Verificar status do servidor
                requisicao.operacao.operacao = 'status'
                
            case 2:  # Pegar timestamp do servidor
                requisicao.operacao.operacao = 'timestamp'
                
            case 3:  # Ver historico de uso
                requisicao.operacao.operacao = 'historico'
                
            case 4:  # Testar echo
                entrada = input('Escreva uma mensagem: ')
                parametros = {
                'mensagem' : entrada
                }
                requisicao.operacao.operacao = 'echo'
                requisicao.operacao.parametros.update(parametros)
                
            case 5:  # Soma
                while True:
                    try:
                        entrada = input('Digite os números separados por vírgula (ex: 10,20,30): ')

                        numeros_validos = [int(x.strip()) for x in entrada.split(',')]
                        
                        numeros_str = ",".join(map(str, numeros_validos))
                        
                        parametros = {
                            'numeros' : numeros_str
                        }

                        requisicao.operacao.operacao = 'soma'
                        requisicao.operacao.parametros.update(parametros)

                        break
                    except ValueError:
                        print('Erro: Digite somente números inteiros separados por vírgula.')
            
            case 9:  # Logout
                requisicao.logout.token = token
        
        if escolha != 9:
            requisicao.operacao.token = token

        requisicao = requisicao.SerializeToString()
        resultado = enviar_mensagem(sessao, requisicao, protobuf=True)
        resultado_pb = pb.Resposta()
        resultado_pb.ParseFromString(resultado)
        print(f"\nO servidor retornou: {resultado_pb}")
        

        if escolha == 9:
            if resultado_pb.WhichOneof('tipo') == 'ok':
                print(f"Logout realizado com sucesso!")
                pausar()
            else:
                print(f"Erro ao tentar realizar logout!")
                pausar()
            break

        pausar()