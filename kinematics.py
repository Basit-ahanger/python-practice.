u = float(input("Initial Velocity (m/s, downward): "))
g = 9.81 # m/s^2 downward taken as positive.
t = float(input("Time of the motion: (s) "))

s = u * t + (1/2) * g * (t ** 2)
v = u + g * t

print(f"Final Velocity {v:.2f}")
print(f"The Displacement  {s:.2f}")
