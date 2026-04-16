def get_direction(frame_width, x1, x2):
    frame_center = frame_width // 2
    object_center = (x1 + x2) // 2

    offset = object_center - frame_center

    if abs(offset) < 60:
        return "ahead"
    elif offset < 0:
        return "on your left"
    else:
        return "on your right"
