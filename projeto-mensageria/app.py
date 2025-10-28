from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import pika
import json
import os

# Criar nossa lojinha (aplicação FastAPI)
app = FastAPI(title="API de Mensagens")

# Definir como deve ser a mensagem (o molde)
class Mensagem(BaseModel):
    nome: str
    texto: str

# Função para conectar com o RabbitMQ (a caixa de correio)
def conectar_rabbitmq():
    """
    Esta função cria uma conexão com o RabbitMQ
    É como abrir a tampa da caixa de correio
    """
    host = os.getenv('RABBITMQ_HOST', 'rabbitmq')
    credentials = pika.PlainCredentials('admin', 'admin123')
    parameters = pika.ConnectionParameters(
        host=host,
        credentials=credentials
    )
    return pika.BlockingConnection(parameters)

# Endpoint /enviar - onde as pessoas mandam mensagens
@app.post("/enviar")
def enviar_mensagem(mensagem: Mensagem):
    """
    Este é o balcão da nossa lojinha!
    Quando alguém vem e diz: "Quero enviar uma mensagem"
    Este código pega a mensagem e coloca na caixa de correio
    """
    try:
        # 1. Conectar com a caixa de correio (RabbitMQ)
        connection = conectar_rabbitmq()
        channel = connection.channel()
        
        # 2. Criar uma fila (se não existir) chamada "mensagens"
        channel.queue_declare(queue='mensagens', durable=True)
        
        # 3. Transformar a mensagem em texto (JSON)
        mensagem_json = json.dumps({
            "nome": mensagem.nome,
            "texto": mensagem.texto
        })
        
        # 4. Colocar a mensagem na fila
        channel.basic_publish(
            exchange='',
            routing_key='mensagens',
            body=mensagem_json,
            properties=pika.BasicProperties(
                delivery_mode=2,  # Torna a mensagem persistente
            )
        )
        
        # 5. Fechar a conexão
        connection.close()
        
        # 6. Avisar que deu tudo certo!
        return {
            "status": "sucesso",
            "mensagem": f"Mensagem de {mensagem.nome} enviada com sucesso!"
        }
        
    except Exception as e:
        # Se algo der errado, avisar o erro
        raise HTTPException(status_code=500, detail=f"Erro ao enviar mensagem: {str(e)}")

# Endpoint / - página inicial (só para testar se está funcionando)
@app.get("/")
def raiz():
    return {
        "mensagem": "API de Mensagens está funcionando!",
        "endpoints": {
            "POST /enviar": "Enviar uma mensagem para a fila"
        }
    }