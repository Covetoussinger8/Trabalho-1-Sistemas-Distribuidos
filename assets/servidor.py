import socket
import json
from datetime import datetime
from pathlib import Path

CODIGO_ALUNO = '540707'
SERVIDOR_IP = '3.88.99.255'

ARQUIVOS_TOKEN = {
    1: Path('cliente_strings/token.txt'),
    2: Path('cliente_json/token.txt'),
    3: Path('cliente_protobuf/token.txt')
}


def mandar_mensagem(protocolo, msg, porta, servidor=SERVIDOR_IP):
    """Manda msg pro servidor e pega a resposta."""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as conexao:
        try:
            conexao.connect((servidor, porta))
            conexao.sendall(msg.encode('utf-8'))
            resposta = conexao.recv(1024).decode('utf-8')
            return resposta
        except Exception as e:
            print(f"Deu erro ao conectar: {e}")
            exit()


def montar_msg_auth(tipo_protocolo, codigo, horario):
    """Monta a mensagem baseado no tipo de protocolo."""
    match tipo_protocolo:
        case 1:  # String
            return f'AUTH|aluno_id={codigo}|timestamp={horario}|FIM'
        case 2:  # Json
            dados = {
                'tipo': 'autenticar',
                'id_aluno': codigo,
                'timestamp': horario,
            }
            return json.dumps(dados)
        case 3:  # Protobuf
            return ''  # Ainda falta implementar protobuf
        case _:
            raise ValueError(f'Protocolo {tipo_protocolo} invalido!')


def pegar_token(tipo_protocolo, resposta_servidor):
    """Pega o token que vem na resposta do servidor."""
    match tipo_protocolo:
        case 1:  # String
            pedacos = resposta_servidor.split('|')
            parte_token = pedacos[1]
            _, valor_token = parte_token.split('=')
            return valor_token
        case 2:  # Json
            obj = json.loads(resposta_servidor)
            return obj['token']
        case 3:  # Protobuf
            return ''  # Ainda nao implementei
        case _:
            raise ValueError(f'Não existe o protocolo {tipo_protocolo}!')


def gravar_token(tipo_protocolo, valor_token):
    """Salva o token no arquivo certo."""
    caminho_arquivo = ARQUIVOS_TOKEN.get(tipo_protocolo)
    if not caminho_arquivo:
        raise ValueError(f'Ainda não existe arquivo definido para o protocolo {tipo_protocolo}')
    
    caminho_arquivo.parent.mkdir(parents=True, exist_ok=True)
    
    with caminho_arquivo.open('w') as arq:
        arq.write(valor_token)


def fazer_login(tipo_protocolo, porta_servidor, codigo=CODIGO_ALUNO):
    """Faz login no servidor e guarda o token."""
    tipo_protocolo = int(tipo_protocolo)
    horario_atual = datetime.now().strftime('%Y-%m-%dT%H:%M:%S')
    
    try:
        msg = montar_msg_auth(tipo_protocolo, codigo, horario_atual)
        print(msg)
        
        resposta = mandar_mensagem(tipo_protocolo, msg, porta_servidor)
        print(resposta)
        
        token = pegar_token(tipo_protocolo, resposta)
        
        gravar_token(tipo_protocolo, token)
        
        print('Autenticado com sucesso!')
        
    except Exception as e:
        print(f"Erro no login: {e}")
        exit()

    