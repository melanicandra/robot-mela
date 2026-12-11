
class PID:
    def __init__(self, kp, ki, kd,
                 output_min=-100, output_max=100):

        self.kp = kp
        self.ki = ki
        self.kd = kd

        self.output_min = output_min
        self.output_max = output_max

        self.integral = 0.0
        self.previous_error = 0.0

    def update(self, setpoint, measurement, dt):
        if dt <= 0:
            raise ValueError("dt must be positive")

        error = setpoint - measurement

        derivative = (
            error - self.previous_error
        ) / dt

        candidate_integral = (
            self.integral + error * dt
        )

        candidate_output = (
            self.kp * error
            + self.ki * candidate_integral
            + self.kd * derivative
        )

        # Conditional integration anti-windup
        integral_change = self.ki * error * dt

        upper_saturation = (
            candidate_output > self.output_max
            and integral_change > 0
        )

        lower_saturation = (
            candidate_output < self.output_min
            and integral_change < 0
        )

        if not (upper_saturation or lower_saturation):
            self.integral = candidate_integral

        output = (
            self.kp * error
            + self.ki * self.integral
            + self.kd * derivative
        )

        self.previous_error = error

        return max(
            self.output_min,
            min(self.output_max, output)
        )
