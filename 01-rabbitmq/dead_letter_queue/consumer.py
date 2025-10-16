import pika
import json

conn = pika.BlockingConnection(pika.ConnectionParameters(host='localhost'))
channel = conn.channel()

def callback(ch,method,properties,body):
    message = json.loads(body)

    # reject msg --> send dlq
    channel.basic_nack(delivery_tag=method.delivery_tag,requeue=False)


# declare dl exchange & queue
channel.exchange_declare(exchange='dlx',exchange_type='fanout')
channel.queue_declare(queue='dlq' , durable=True)
channel.queue_bind(exchange='dlx',queue='dlq')

# start consuming msg
channel.basic_consume(queue='main_queue',on_message_callback=callback)
print("Waiting for message ...")

# start consume
channel.start_consuming()