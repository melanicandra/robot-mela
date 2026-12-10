# PID Controller

The PID controller regulates motor behavior using
proportional, integral, and derivative terms.

## Controller Parameters

- Kp: 2.0
- Ki: 0.5
- Kd: 0.1
- Output limits: -100 to 100
- Sampling time: 0.1 seconds

## Running the Simulation

Run the following command from the repository root:

    python3 firmware/simulation.py

The simulation uses a simplified first-order
motor model with a setpoint of 50.
