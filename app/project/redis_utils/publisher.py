from .redis_client import r
import time


for pub in range(1, 10):
   r.publish("hw_channel", f"Hello Redis! Message #{pub}")
   time.sleep(1)

