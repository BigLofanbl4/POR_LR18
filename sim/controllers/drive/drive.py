import json
from pathlib import Path

from controller import Supervisor
from motion import passed, speed

robot = Supervisor()
body = robot.getSelf()
motors = [robot.getDevice(name) for name in ("left", "right")]
for motor in motors:
    motor.setPosition(float("inf"))
    motor.setVelocity(0.0)

stopped = 0
ok = False
while robot.step(16) != -1:
    x, y, _ = body.getPosition()
    t = robot.getTime()
    v = speed(x)
    for motor in motors:
        motor.setVelocity(v / 0.04)
    stopped = stopped + 1 if v == 0 else 0
    if stopped >= 16 or t > 15:
        ok = stopped >= 16 and passed(x, y, t)
        break

result = dict(ok=ok, x_m=round(x, 4), y_m=round(y, 4), sim_s=round(t, 3))
Path("/results/sitl.json").write_text(json.dumps(result))
print(result, flush=True)
robot.simulationQuit(0 if ok else 1)
