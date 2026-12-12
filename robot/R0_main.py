from pybricks.pupdevices import Motor
from pybricks.robotics import DriveBase
from pybricks.tools import hub_menu
from pybricks.parameters import Port, Direction

import R0_LeafcutterFrenzy
import R1_BiocentricArchitecture
import R2_ForestElder
import R3_HumoungousFungus

try:
    print("=================R0======================")
    left_motor = Motor(Port.F, Direction.COUNTERCLOCKWISE)
    right_motor = Motor(Port.B)

    robot = DriveBase(
        left_motor,
        right_motor,
        wheel_diameter=56,
        axle_track=97.5
    )   
        
    choice = hub_menu("1", "2", "3", "4")
    if choice == "1":
        R0_LeafcutterFrenzy.run(robot)
    elif choice == "2":
        R2_ForestElder.run(robot)
    elif choice == "3": 
        R1_BiocentricArchitecture.run(robot)
    elif choice == "4":
        R3_HumoungousFungus.run(robot)

    print("=======================================")
except Exception as e:
    print("!!! Error: ", e)
    raise
