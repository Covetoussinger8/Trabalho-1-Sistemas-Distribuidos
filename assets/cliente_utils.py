from pathlib import Path
from assets.servidor import (
    MATRICULA_ALUNO,
    fazer_login
)

def ler_arquivo_token(caminho_arquivo):
    try:
        with open(caminho_arquivo, 'r') as arquivo:
            return arquivo.read().strip()
    except FileNotFoundError:
        return None


def inicializar_cliente(sessao, tipo_protocolo, porta, caminho_token, funcao_validar_token):
    token_salvo = ler_arquivo_token(caminho_token)
    
    # Se não tem token ou o token está inválido, tentar autenticar
    if token_salvo is None or not funcao_validar_token(sessao, tipo_protocolo, token_salvo):
        print("Autenticando no servidor...")
        fazer_login(sessao, tipo_protocolo)
        token_salvo = ler_arquivo_token(caminho_token)
    
    return token_salvo


def exibir_menu_operacoes():
    print('\nOperações disponíveis:')
    print('1 - Verificar status do servidor')
    print('2 - Pegar timestamp do servidor')
    print('3 - Ver histórico de uso')
    print('4 - Testar echo')
    print('5 - Fazer soma')
    print('9 - Fazer logout')
    print()


def ler_opcao_usuario():
    try:
        return int(input('Digite uma opção: '))
    except ValueError:
        return None


def validar_opcao(opcao):
    return opcao in (1, 2, 3, 4, 5, 9)


def pausar():
    input('\nAperte ENTER para continuar...')


def mostrar_erro_opcao_invalida():
    print('\nOpção inválida, escolha algo do menu')


def mostrar_erro_entrada_invalida():
    print('\nErro: digite um número válido')