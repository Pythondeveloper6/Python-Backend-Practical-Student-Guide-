import pika
import json

conn = pika.BlockingConnection(pika.ConnectionParameters(host='localhost'))
channel = conn.channel()

# main queue 
channel.queue_declare(
    queue='main_queue', 
    durable=True,
    arguments={
        'x-dead-letter-exchange': 'dlx',  # Dead-letter exchange
        }
    )


# prepare message
msg = {
    'task' : 'Send Email',
    'content': 'send order configrmation email'
}

# publish
channel.basic_publish(
        exchange='',
        routing_key = 'main_queue',
        body = json.dumps(msg)
    )

print('Message Was Sent')



