from controller import Robot

robot = Robot()
timestep = int(robot.getBasicTimeStep())

left = robot.getDevice("left_motor")
right = robot.getDevice("right_motor")

for motor in [left, right]:
    motor.setPosition(float("inf"))
    motor.setVelocity(0.0)

print("MOTOR TEST STARTED", flush=True)

while robot.step(timestep) != -1:
    left.setVelocity(1.0)
    right.setVelocity(1.0)
