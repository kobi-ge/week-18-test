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
    
    def get_element(self, key):
        try:
            element = self.r.rpop(key)
            if element:
                return json.loads(element)
            return None
        except RedisError as e:
            print("error getting element from redis")
            raise e
        
    def insert(self, key, value):
        try:
            self.r.set(key, value, ex=60)
            print(f"key {key} inserted to redis")
        except RedisError as e:
            print("error inserting to redis")
            raise e
        
    def get_value(self, key):
        try:
            result = self.r.get(key)
            print(f"got key {key} from redis")
            return result
        except RedisError as e:
            print("error getting from redis")
            raise e
        
        

r = ConnectRedis()
r.connect()