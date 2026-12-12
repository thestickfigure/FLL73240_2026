from pybricks.tools import wait

def drive_until_white(
    robot,
    sensor,
    threshold=22,
    speed=100,
    max_distance=300,
):
    ### Drive until a bright surface is detected.
    ### Returns True if detected, False if distance
    ### limit is reached.
    start = robot.distance()
    found = False

    try:
        robot.drive(speed, 0)

        while abs(robot.distance() - start) < max_distance:
            if sensor.reflection() >= threshold:
                found = True
                break
            wait(10)
    finally:
        robot.stop()

    return found



def drive_to_white_black(
    robot,
    sensor,
    speed=100,
    white_threshold=55,
    black_threshold=20,
    max_distance=350,
    stable_samples=2):
    ### Find a white band followed by a black band.
    #### Returns True on detection, False if not found.
    start_distance = robot.distance()
    state = "FIND_WHITE"
    count = 0
    found = False

    try:
        robot.drive(speed, 0)

        while abs(robot.distance() - start_distance) < max_distance:
            reflection = sensor.reflection()

            if state == "FIND_WHITE":
                if reflection >= white_threshold:
                    count += 1
                    if count >= stable_samples:
                        state = "FIND_BLACK"
                        count = 0
                else:
                    count = 0

            elif state == "FIND_BLACK":
                if reflection <= black_threshold:
                    count += 1
                    if count >= stable_samples:
                        found = True
                        break
                else:
                    count = 0

            wait(10)

    finally:
        robot.stop()

    return found
