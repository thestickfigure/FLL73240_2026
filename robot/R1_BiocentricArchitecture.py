from pybricks.pupdevices import Motor
from pybricks.parameters import Port
from pybricks.tools import wait

def run(robot):
    print("============R1===========================")
    ### Starting point==(p,3) 
    # hub.speaker.beep(1200, 300)
    arm = Motor(Port.A)
    robot.settings(straight_speed=400, straight_acceleration=200)
    wait(10)

    ## start 
    arm.run_angle(140, -160) # go up
    wait(50)
    # boop, bzzt, zeet, ding
    robot.straight(375)
    wait(50)
    arm.run_angle(140, 160) # go down
    # boop, bzzt, zeet, ding
    robot.settings(straight_speed=200, straight_acceleration=300)
    robot.straight(-80)
    wait(50)
    robot.straight(20)   
    arm.run_angle(200, -200)
    # boop, bzzt, zeet, ding
    wait(50)
    robot.straight(-420)
    print("...andddddd we're done! 40 points! Or not...")
    
