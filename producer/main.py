from utils import *
from redis_connection import *


def main():
    data = read_file("data/border_alerts.json")
    print("data read from file")
    for element in data:
        r.push_to_correct_queue("check", element)


main()