from mongo_connection import *
from redis_connection import *
from utils import *
from mongo_connection import *


def main():
    while True:
        try:
            element = r.get_element("URGENT")
            if not element:
                element = r.get_element("NORMAL")
            element = add_insertion_time(element)
            client.insert(element)
        except Exception as e:
            print("exception occurred")
            raise e
main()
