from mongo_connection import *

def get_border_priority_alerts():
    query = [{"$match": {"priority": "URGENT"}},{"$group": {"_id": "$border", "totalurgent": {"$sum": 1}}}]
    return client.get_data(query)

def get_top_urgent_zones():
    query = [{"$match": {"priority": "URGENT"}},{"$group": {"_id": "$border", "totalurgent": {"$sum": 1}}}, {"$sort": {"totalurgent": -1}} ]
    return client.get_data(query)

def get_distance_distribution():
    query = {}
    return client.get_data(query)

def get_low_visibility_high_activity():
    query = {}
    return client.get_data(query)

def get_hot_zones():
    query = {}
    return client.get_data(query)