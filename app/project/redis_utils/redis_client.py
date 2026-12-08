import redis
from project import config
from datetime import timedelta


r = redis.Redis(
    host=config.REDIS_HOST,
    port=config.REDIS_PORT,
    decode_responses=True,
    username=config.REDIS_USERNAME,
    password=config.REDIS_PASSWORD,
)


r.set('car', 'Tesla')
r.set('pet', 'Musia',ex=timedelta(hours=2))

r.rpush('shoping_list', 'banana')
r.rpush('shoping_list', 'milk')
r.rpush('shoping_list', 'white_bread')
r.expire('shoping_list', timedelta(days=7))

r.hset('ingridients', mapping={"flour": 250, "milk": 500})
r.hset('ingridients', mapping={'sugar': 300})
r.hset('ingridients', mapping={'sugar': 500})