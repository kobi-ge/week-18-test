from utils import *
from redis_connection import *
from priority_logic import *


def main():
    data = read_file("data/border_alerts.json")
    print("data read from file")
    for element in data:
        set_priority = priority_logic(element)
        r.push_to_correct_queue(element['priority'], element)


main()