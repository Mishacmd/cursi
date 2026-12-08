from .redis_client import r


subscriber = r.pubsub()
subscriber.subscribe("hw_channel")

for message in subscriber.listen():
    print(f'message: {message["data"]}')