def priority_logic(element):
    state = "NORMAL"
    if element['weapons_count'] > 0 or \
        element['distance_from_fence_m'] <= 50 or \
        element['people_count'] >= 8 or \
        element['vehicle_type'] == "truck":
        state = "URGENT"
    elif (element['distance_from_fence_m'] <= 150 and element['people_count'] >= 4) or \
        (element['vehicle_type'] == "jeep" and element['people_count'] >= 3):
        state = "URGENT"

    element['priority'] = state
    return element