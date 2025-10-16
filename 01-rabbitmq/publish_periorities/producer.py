import pika
import json

conn = pika.BlockingConnection(pika.ConnectionParameters(host='localhost'))
channel = conn.channel()

channel.exchange_declare('priority_exchange',exchange_type='direct')
channel.queue_declare(
	queue='priority_queue',
	arguments={
		'x-max-priority' : 10
		}
	)
channel.queue_bind(
	exchange='priority_exchange',
	queue='priority_queue',
	routing_key='priority_key'
	)


messages = [
	("Message 1 - 1",1),
	("Message 2 - 1",10),
	("Message 3 - 1",8),
	("Message 4 - 1",7),
	("Message 5 - 1",9),
	("Message 6 - 1",2),
	("Message 7 - 1",6),
	("Message 8 - 1",10),
]

for ms , pr in messages:
	print(f"Sending message: {ms} with priority:{pr} ")
	channel.basic_publish(
		exchange='priority_exchange',
		routing_key='priority_key',
		body=ms,
		properties=pika.BasicProperties(
			priority = pr
		)
	)














