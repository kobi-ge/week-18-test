from mongo_connection import *
from redis_connection import *
from utils import *


def main():
    while True:
        try:
            element = r.get_element("URGENT")
            if not element:
                element = r.get_element("NORMAL")
            element = add_insertion_time(element)
            
            
