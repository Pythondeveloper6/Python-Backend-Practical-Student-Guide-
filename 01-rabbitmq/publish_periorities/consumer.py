import pika
import json

conn = pika.BlockingConnection(pika.ConnectionParameters(host='localhost'))
channel = conn.channel()

def callback(ch,method,properties,body):
	print(f"Recieved:{body} with priority {properties.priority}")

	# ack
	channel.basic_ack(delivery_tag=method.delivery_tag)


print("Waiting for messages")
channel.basic_consume(queue='priority_queue',on_message_callback=callback)
channel.start_consuming()
