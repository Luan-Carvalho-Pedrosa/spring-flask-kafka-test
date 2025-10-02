import os
import logging
from flask import Flask
from kafka import KafkaConsumer
import telegram
import threading
import json
from dotenv import load_dotenv

# Configurar logging
logging.basicConfig(level=logging.DEBUG, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

load_dotenv('env.properties')

app = Flask(__name__)

# Configurações
BOT_TOKEN = os.getenv('TELEGRAM_TOKEN')
CHAT_ID = os.getenv('CHAT_ID')
KAFKA_BOOTSTRAP_SERVERS = os.getenv('KAFKA_BOOTSTRAP_SERVERS', 'localhost:9092')
TOPIC = "person-topic"

# Validar variáveis obrigatórias
if not BOT_TOKEN or not CHAT_ID:
    logger.error("TELEGRAM_TOKEN e CHAT_ID devem ser configurados no env.properties")
    raise ValueError("TELEGRAM_TOKEN e CHAT_ID devem ser configurados no env.properties")

# Configurar o bot do Telegram
logger.info("Inicializando bot do Telegram")
bot = telegram.Bot(token=BOT_TOKEN)

# Função para consumir mensagens do Kafka
def kafka_consumer():
    try:
        logger.info(f"Conectando ao Kafka em {KAFKA_BOOTSTRAP_SERVERS} para o tópico {TOPIC}")
        consumer = KafkaConsumer(
            TOPIC,
            bootstrap_servers=KAFKA_BOOTSTRAP_SERVERS,
            value_deserializer=lambda x: json.loads(x.decode('utf-8')),
            auto_offset_reset='earliest',
            enable_auto_commit=True
        )
        for message in consumer:
            person = message.value
            message_text = f"Nova pessoa cadastrada: {person['nome']} ({person['email']})"
            logger.info(f"Enviando mensagem ao Telegram: {message_text}")
            bot.send_message(chat_id=CHAT_ID, text=message_text)
    except Exception as e:
        logger.error(f"Erro no consumidor Kafka: {e}")

# Iniciar o consumidor Kafka em uma thread separada
def start_kafka_consumer():
    logger.info("Iniciando thread do consumidor Kafka")
    thread = threading.Thread(target=kafka_consumer)
    thread.daemon = True
    thread.start()

# Rota simples para verificar se a API está ativa
@app.route('/')
def home():
    logger.info("Rota / acessada")
    return "API Flask rodando!"

if __name__ == '__main__':
    logger.info("Iniciando API Flask")
    start_kafka_consumer()
    app.run(host='0.0.0.0', port=5000)