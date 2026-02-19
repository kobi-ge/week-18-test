def redis_cache_layer(key, r):
    result = r.get_value(key)
    if result:
        print("cache hit")
        return result
    print("cache miss")
    return None