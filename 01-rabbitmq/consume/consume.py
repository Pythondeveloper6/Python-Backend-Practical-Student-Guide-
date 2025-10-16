import pika
import json

conn = pika.BlockingConnection(pika.ConnectionParameters(host='localhost'))
channel = conn.channel()



def callback(ch,method,properties,body):
	print(f"Recieved {body}")



channel.exchange_declare('products_exchange',exchange_type='direct')
channel.queue_declare('products_list_queue')
channel.queue_bind(exchange='products_exchange',queue='products_list_queue',routing_key='products_list_routing_key')


channel.basic_consume(queue='products_list_queue',on_message_callback=callback)
print("Waiting for Messages ...")
channel.start_consuming()

