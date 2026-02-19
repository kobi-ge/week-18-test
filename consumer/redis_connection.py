import redis
from redis import RedisError
import os
import json


host = os.getenv("REDIS_HOST")
port = int(os.getenv("REDIS_PORT"))


class ConnectRedis:
    def __init__(self):
        self.r = None

    def connect(self):
        self.r = redis.Redis(host=host, port=port, db=0, decode_responses=True)
        return self.r
    
    def get_element(self, key, value):
        try:
            element = self.r.rpop(key)
            return json.loads(element)
        except RedisError as e:
            print("error inserting to redis")
            raise e
        

r = ConnectRedis()
r.connect()