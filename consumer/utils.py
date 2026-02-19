import time
from datetime import datetime

def add_insertion_time(element):
    element['insertion_time'] = datetime.now().__str__()
    return element
