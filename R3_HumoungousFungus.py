from pybricks.tools import wait

def run(robot):
    print("=================R3======================")

    ## starting position D or 1 extra after the first black from right
    robot.settings(straight_speed=900, straight_acceleration=850)
    wait(10)
    
    robot.straight(750)
    wait(50)
    robot.turn(-30)
    wait(100)
    robot.straight(-100)
    wait(50)
    robot.straight(-625)
