# 📬 Projeto de Mensageria com FastAPI e RabbitMQ

Sistema simples de mensageria usando FastAPI, RabbitMQ e Docker.

## 🎯 O que este projeto faz?

- Recebe mensagens através de uma API REST
- Armazena as mensagens em uma fila (RabbitMQ)
- Um consumidor lê e exibe as mensagens no terminal

## 🛠️ Tecnologias utilizadas

- **FastAPI**: Framework web Python
- **RabbitMQ**: Sistema de mensageria
- **Docker**: Containerização
- **Pika**: Cliente Python para RabbitMQ

## 🚀 Como executar

### Pré-requisitos
- Docker Desktop instalado e rodando
- Docker Compose instalado

### Passos para executar:

1. Clone este repositório
2. Navegue até a pasta do projeto
3. Execute o comando:
```bash
docker-compose up --build
```

4. Aguarde os containers subirem

5. Em outro terminal, execute o consumidor:
```bash
docker exec -it fastapi_app python consumer.py
```

## 📡 Endpoints da API

### GET /
Retorna informações sobre a API

### POST /enviar
Envia uma mensagem para a fila

**Exemplo de requisição:**
```json
{
  "nome": "João",
  "texto": "Olá, esta é uma mensagem de teste!"
}
```

## 🧪 Como testar

Acesse: http://localhost:8000/docs

Ou use curl:
```bash
curl -X POST "http://localhost:8000/enviar" \
  -H "Content-Type: application/json" \
  -d '{"nome":"Maria","texto":"Teste de mensagem"}'
```

## 📊 Painel do RabbitMQ

Acesse: http://localhost:15672
- Usuário: admin
- Senha: admin123

## 👨‍💻 Autor

Desenvolvido como projeto de aprendizado.
```

3. Salve: `Ctrl + S`

---

## ✅ PASSO 11: Verificar se todos os arquivos foram criados

Agora vamos conferir! No painel esquerdo do VS Code, você deve ver estes arquivos:
```
projeto-mensageria/
├── .gitignore
├── app.py
├── consumer.py
├── docker-compose.yml
├── Dockerfile
├── README.md
└── requirements.txt