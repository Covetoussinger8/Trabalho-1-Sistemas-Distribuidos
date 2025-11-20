# Trabalho 1 - Sistemas Distribuídos

**Aluno:** Leonardo Monteiro de Sousa  
**Matrícula:** 540707  
**Disciplina:** Sistemas Distribuídos - UFC

## Descrição

Implementação de clientes para três protocolos de comunicação diferentes:
- **Strings**: Protocolo baseado em texto simples
- **JSON**: Protocolo estruturado legível
- **Protocol Buffers**: Protocolo binário eficiente

## Requisitos

- Python 3.10 ou superior
- Conexão com internet (para acessar o servidor remoto)

## Instalação

1. Clone ou baixe o repositório

2. Instale as dependências:
```bash
pip install -r requirements.txt
```

3. Compile o arquivo Protocol Buffers (apenas se necessário):
```bash
cd cliente_protobuf
protoc --python_out=. sd_protocol.proto
```

## Como Executar

Execute o programa principal:
```bash
python main.py
```

Escolha o protocolo desejado:
- `1` - Protocolo Strings
- `2` - Protocolo JSON
- `3` - Protocolo Protobuf
- `0` - Sair

## Operações Disponíveis

Após conectar, você pode executar:

1. **Status** - Verificar status do servidor
2. **Timestamp** - Obter timestamp do servidor
3. **Histórico** - Ver histórico de operações
4. **Echo** - Testar conectividade com mensagem
5. **Soma** - Calcular soma de números
9. **Logout** - Encerrar sessão

## Estrutura do Projeto

```
trabalho_1_sd/
├── main.py                      # Programa principal
├── requirements.txt             # Dependências
├── assets/
│   ├── servidor.py             # Funções de conexão e autenticação
│   └── cliente_utils.py        # Utilitários dos clientes
├── cliente_strings/
│   ├── cliente_strings.py      # Cliente protocolo Strings
│   └── token.txt               # Token de sessão (gerado)
├── cliente_json/
│   ├── cliente_json.py         # Cliente protocolo JSON
│   └── token.txt               # Token de sessão (gerado)
└── cliente_protobuf/
    ├── cliente_protobuf.py     # Cliente protocolo Protobuf
    ├── sd_protocol.proto       # Definição Protocol Buffers
    ├── sd_protocol_pb2.py      # Código gerado (compilado)
    └── token.txt               # Token de sessão (gerado)
```

## Observações

- Os tokens de sessão são salvos automaticamente em arquivos `.txt` em cada diretório de cliente
- A autenticação é feita automaticamente ao conectar
- O sistema valida tokens salvos antes de tentar nova autenticação
- Certifique-se de fazer logout (opção 9) para encerrar a sessão corretamente

## Servidor

**IP:** 3.88.99.255  
**Portas:**
- Strings: 8080
- JSON: 8081
- Protobuf: 8082
