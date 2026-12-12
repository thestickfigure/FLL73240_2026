from pybricks.tools import wait

def run(robot):    
    print("================L1=======================")

    robot.settings(straight_speed=600, straight_acceleration=200)
    wait(10)

    robot.straight(370)
    wait(200)

    robot.settings(straight_speed=900, straight_acceleration= 220)
    robot.straight(-350)
    

