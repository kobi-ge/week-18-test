from fastapi import APIRouter, HTTPException

from utils import *
from mongo_connection import *
from redis_connection import *
from dal import *


router = APIRouter()


@router.get("/analytics/alerts-by-border-and-priority")
def get_alerts():
    try:
        key = "/analytics/alerts-by-border-and-priority"
        result = redis_cache_layer(key, r)
        if result:
            return json.dumps(result)
        result = get_border_priority_alerts()
        r.insert(key, result)
        return result
    except HTTPException as e:
        return e

@router.get("/analytics/top-urgent-zones")
def urgent_zones():
    try:
        key = "/analytics/top-urgent-zones"
        result = redis_cache_layer(key, r)
        if result:
            return json.dumps(result)
        result = get_top_urgent_zones()
        r.insert(key, result)
        return result
    except HTTPException as e:
        return e

@router.get("/analytics/distance-distribution")
def urgent_zones():
    try:
        key = "/analytics/distance-distribution"
        result = redis_cache_layer(key, r)
        if result:
            return result
        result = get_distance_distribution()
        r.insert(key, result)
        return result
    except HTTPException as e:
        return e

@router.get("/analytics/low-visibility-high-activity")
def visibility_activity():
    try:
        key = "/analytics/low-visibility-high-activity"
        result = redis_cache_layer(key, r)
        if result:
            return result
        result = get_low_visibility_high_activity()
        r.insert(key, result)
        return result
    except HTTPException as e:
        return e

@router.get("/analytics/hot-zones")
def hot_zones():
    try:
        key = "/analytics/hot-zones"
        result = redis_cache_layer(key, r)
        if result:
            return result
        result = get_hot_zones()
        r.insert(key, result)
        return result
    except HTTPException as e:
        return e
