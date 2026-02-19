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
    
    def push_to_correct_queue(self, equeue_name, element):
        try:
            self.r.lpush(equeue_name, json.dumps(element))
            print(f"element {element} was pushed to queue: {equeue_name}")
        except RedisError as e:
            print(f"error pushing to queue: {equeue_name} in redis")
            raise 
        

r = ConnectRedis()
r.connect()