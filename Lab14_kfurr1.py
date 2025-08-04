import matplotlib.pyplot as plt
import math

# Spiral parameters
a = 0
b = 0.1
theta_values = range(0, 720)  # More steps = smoother spiral

# Lists to hold x and y coordinates
x_values = []
y_values = []

# Create the spiral by looping through angles
for theta_deg in theta_values:
    theta_rad = math.radians(theta_deg)
    r = a + b * theta_rad
    x = r * math.cos(theta_rad)
    y = r * math.sin(theta_rad)
    x_values.append(x)
    y_values.append(y)

# Plotting the spiral
plt.figure(figsize=(6, 6))
plt.plot(x_values, y_values, color='purple', linewidth=2, linestyle='-')
plt.title("Archimedean Spiral")
plt.axis('equal')  # Makes the x and y axes scale equally
plt.grid(True)
plt.show()
