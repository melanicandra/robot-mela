
from pid import PID

controller = PID(
    kp=2.0,
    ki=0.5,
    kd=0.1
)

setpoint = 50.0
measurement = 0.0
dt = 0.1

print("Time | Setpoint | Actual | Output")

for step in range(100):
    output = controller.update(
        setpoint,
        measurement,
        dt
    )

    # Simplified first-order motor model
    measurement += (
        output - measurement
    ) * dt

    print(
        f"{step * dt:.1f}s | "
        f"{setpoint:.2f} | "
        f"{measurement:.2f} | "
        f"{output:.2f}"
    )
