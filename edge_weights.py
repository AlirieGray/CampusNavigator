import math

# Calculate normal and crowded walking times
def calculate_edge_weights(distance, congestion=1.5):

    # Assumed walking speed in meters per minute
    walking_speed = 80

    # Calculate estimated walking times
    normal = distance / walking_speed
    crowded = normal * congestion

    # Round up to whole minutes
    return math.ceil(normal), math.ceil(crowded)