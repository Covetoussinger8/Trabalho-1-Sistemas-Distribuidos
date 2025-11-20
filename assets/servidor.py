import socket
import json
import struct
import cliente_protobuf.sd_protocol_pb2 as pb
from datetime import datetime
from pathlib import Path


MATRICULA_ALUNO = '540707'
IP_SERVIDOR = "3.88.99.255"


ARQUIVOS_TOKEN = {
    'strings': Path('cliente_strings/token.txt'),
    'json': Path('cliente_json/token.txt'),
    'protobuf': Path('cliente_protobuf/token.txt')
}

PORTAS = {
    'strings': 8080,
    'json': 8081,
    'protobuf': 8082
}


def gerar_sessao():
    sessao = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    return sessao


def enviar_mensagem(sessao, mensagem, protobuf=False):
    try:
        if not protobuf:
            sessao.sendall(mensagem.encode('utf-8'))
            resposta = sessao.recv(1024).decode('utf-8')
        else:
            tamanho = len(mensagem)
            header = struct.pack('>I', tamanho)
            mensagem = header + mensagem

            sessao.sendall(mensagem)
            _ = sessao.recv(4)

            resposta = sessao.recv(1024)

        return resposta
    except Exception as e:
        print(f"Erro ao tentar conectar: {e}")


def montar_msg_autenticacao(tipo_protocolo, matricula, horario):
    match tipo_protocolo:
        case 'strings':
            return f'AUTH|aluno_id={matricula}|timestamp={horario}|FIM'
        
        case 'json':
            dados = {
                'tipo': 'autenticar',
                'aluno_id': matricula,
                'timestamp': horario,
            }
            return json.dumps(dados)
        
        case 'protobuf':
            mensagem = pb.Requisicao()
            mensagem.auth.aluno_id = matricula
            mensagem.auth.timestamp_cliente = horario
            return mensagem.SerializeToString()

        case _:
            raise ValueError(f'Protocolo {tipo_protocolo} invalido!')


def isolar_token(tipo_protocolo, resposta_servidor):
    match tipo_protocolo:
        case 'strings':
            partes = resposta_servidor.split('|')
            parte_token = partes[1]
            _, valor_token = parte_token.split('=')
            return valor_token
        case 'json':
            obj = json.loads(resposta_servidor)
            return obj['token']
        case 'protobuf':  # Protobuf
            if isinstance(resposta_servidor, bytes):
                resposta_pb = pb.Resposta()
                resposta_pb.ParseFromString(resposta_servidor)
            else:
                resposta_pb = resposta_servidor

            return resposta_pb.ok.dados['token']

        case _:
            raise ValueError(f'Não existe o protocolo {tipo_protocolo}!')


def gravar_token(tipo_protocolo, valor_token):
    caminho_arquivo = ARQUIVOS_TOKEN.get(tipo_protocolo)
    if not caminho_arquivo:
        raise ValueError(f'Ainda não existe arquivo definido para o protocolo {tipo_protocolo}')
    
    caminho_arquivo.parent.mkdir(parents=True, exist_ok=True)
    
    with caminho_arquivo.open('w') as arq:
        arq.write(valor_token)


def validar_token(sessao, tipo_protocolo, valor_token):
    match tipo_protocolo:
        case 'strings':
            mensagem_status = f'OP|token={valor_token}|operacao=status|FIM'
            resultado = enviar_mensagem(sessao, mensagem_status)
    
            if resultado.startswith('ERROR'):
                return False
            return True
        
        case 'json':
            mensagem_status = {
                'tipo': 'operacao',
                'token': valor_token,
                'operacao': 'status',
                'timestamp': datetime.now().strftime('%Y-%m-%dT%H:%M:%S')
            }
            mensagem_status = json.dumps(mensagem_status)
            resultado = enviar_mensagem(sessao, mensagem_status)
            resultado = json.loads(resultado)

            if resultado.get('sucesso') == False:
                return False
            
            return True
            
        case 'protobuf':
            mensagem_status = pb.Requisicao()
            mensagem_status.operacao.token = valor_token
            mensagem_status.operacao.operacao = 'status'
            mensagem_status = mensagem_status.SerializeToString()
            resultado = enviar_mensagem(sessao, mensagem_status, protobuf=True)
            resultado_pb = pb.Resposta()
            resultado_pb.ParseFromString(resultado)
            
            if resultado_pb.WhichOneof('tipo') == 'erro':
                return False
            
            return True



def fazer_login(sessao, tipo_protocolo, matricula=MATRICULA_ALUNO):
    horario_atual = datetime.now().strftime('%Y-%m-%dT%H:%M:%S')
    
    try:
        mensagem = montar_msg_autenticacao(tipo_protocolo, matricula, horario_atual)
        print(mensagem)
        
        if tipo_protocolo != 'protobuf':
            resposta = enviar_mensagem(sessao, mensagem)
        else:
            resposta = enviar_mensagem(sessao, mensagem, protobuf=True)
            resposta_pb = pb.Resposta()
            resposta_pb.ParseFromString(resposta)
            resposta = resposta_pb

        print(resposta)
        
        token = isolar_token(tipo_protocolo, resposta)
        
        gravar_token(tipo_protocolo, token)
        
        print('Autenticado com sucesso!')
        
    except Exception as e:
        print(f"Erro no login: {e}")
        exit()

    