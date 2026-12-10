def can_cross_bridge(strength):
    return strength >= 50


def add_ruin_points(points):
    return points + 10


def help_traveler(points, already_helped):
    if not already_helped:
        points += 5

    return points, True 