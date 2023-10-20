# _*_ coding: utf-8 _*_
# Time:     2023/10/16 15:22
# Author:   Otter.Lin
# Describe:
import pika

# 无密码
# connection = pika.BlockingConnection(pika.ConnectionParameters('121.41.12.130'))

# 有密码
credentials = pika.PlainCredentials("admin","admin")
connection = pika.BlockingConnection(pika.ConnectionParameters('121.41.12.130',credentials=credentials))

channel = connection.channel()

# 声明一个队列
channel.queue_declare(queue='hello')

channel.basic_publish(exchange='',
                      routing_key='hello',
                      body='请叫我longge')
print("Sent 'llnb'")
connection.close()