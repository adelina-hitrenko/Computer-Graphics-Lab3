import math
import matplotlib.pyplot as plt

# параметри
CENTER_X, CENTER_Y = 480, 480
n = 6
alpha_deg = 10 * (n + 1)
alpha = math.radians(alpha_deg)

INPUT_FILE = "DS6.txt"
OUTPUT_IMAGE = "result.png"

# зчитування даних
points = []
with open(INPUT_FILE, "r") as f:
    for line in f:
        x, y = map(int, line.split())
        points.append((x, y))

# афінне перетворення
transformed_points = []
for x, y in points:
    x_new = CENTER_X + (x - CENTER_X) * math.cos(alpha) - (y - CENTER_Y) * math.sin(alpha)
    y_new = CENTER_Y + (x - CENTER_X) * math.sin(alpha) + (y - CENTER_Y) * math.cos(alpha)
    transformed_points.append((x_new, y_new))

# відображення
plt.figure(figsize=(6, 6), dpi=160)
plt.scatter(
    [p[0] for p in transformed_points],
    [p[1] for p in transformed_points],
    s=1,
    color="blue"
)

plt.xlim(0, 960)
plt.ylim(0, 960)
plt.gca().set_aspect('equal', adjustable='box')
plt.title(f"Affine rotation by {alpha_deg} degrees")
plt.axis("on")

# збереження
plt.savefig(OUTPUT_IMAGE)
plt.close()

print("Зображення збережено у файл:", OUTPUT_IMAGE)
