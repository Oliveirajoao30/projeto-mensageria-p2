import pika
import json
import time
import os

def conectar_rabbitmq():
    """
    Conecta com o RabbitMQ
    Tenta várias vezes caso ainda não esteja pronto
    """
    host = os.getenv('RABBITMQ_HOST', 'rabbitmq')
    credentials = pika.PlainCredentials('admin', 'admin123')
    parameters = pika.ConnectionParameters(
        host=host,
        credentials=credentials
    )
    
    # Tentar conectar até 30 vezes (espera 2 segundos entre tentativas)
    for tentativa in range(30):
        try:
            connection = pika.BlockingConnection(parameters)
            print("✅ Conectado ao RabbitMQ!")
            return connection
        except Exception as e:
            print(f"⏳ Tentativa {tentativa + 1}/30: Aguardando RabbitMQ ficar pronto...")
            time.sleep(2)
    
    raise Exception("❌ Não foi possível conectar ao RabbitMQ")

def processar_mensagem(ch, method, properties, body):
    """
    Esta função é chamada cada vez que chega uma nova mensagem!
    É como o ajudante abrindo uma carta e lendo em voz alta
    """
    try:
        # Transformar o texto JSON de volta em dicionário
        mensagem = json.loads(body)
        
        # Exibir a mensagem no terminal (o print que o exercício pediu!)
        print("\n" + "="*50)
        print("📬 NOVA MENSAGEM RECEBIDA!")
        print("="*50)
        print(f"👤 Nome: {mensagem['nome']}")
        print(f"💬 Texto: {mensagem['texto']}")
        print("="*50 + "\n")
        
        # Confirmar que processamos a mensagem
        ch.basic_ack(delivery_tag=method.delivery_tag)
        
    except Exception as e:
        print(f"❌ Erro ao processar mensagem: {e}")

def main():
    """
    Função principal que inicia o consumidor
    """
    print("🚀 Iniciando o consumidor de mensagens...")
    
    # Conectar com RabbitMQ
    connection = conectar_rabbitmq()
    channel = connection.channel()
    
    # Declarar a fila (garantir que ela existe)
    channel.queue_declare(queue='mensagens', durable=True)
    
    # Configurar para processar uma mensagem por vez
    channel.basic_qos(prefetch_count=1)
    
    # Dizer: "Ei, quando chegar mensagem na fila 'mensagens', chame a função processar_mensagem"
    channel.basic_consume(
        queue='mensagens',
        on_message_callback=processar_mensagem
    )
    
    print("👂 Aguardando mensagens... (Pressione Ctrl+C para sair)")
    print("-" * 50)
    
    # Ficar esperando mensagens para sempre
    try:
        channel.start_consuming()
    except KeyboardInterrupt:
        print("\n👋 Encerrando consumidor...")
        channel.stop_consuming()
        connection.close()

# Iniciar o programa
if __name__ == "__main__":
    main()