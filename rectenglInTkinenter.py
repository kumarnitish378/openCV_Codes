import tkinter as tk
import math

root = tk.Tk()

root.title('Rectangle in tkinter')

root.geometry('300x200')

rect = tk.Canvas(root, width=300, height=200)

# Create a rotated rectangle using polygon
# Define rectangle center and dimensions
center_x, center_y = 150, 100
width, height = 100, 60
angle = 5  # rotation angle in degrees

# Convert angle to radians
angle_rad = math.radians(angle)

# Calculate the four corners of the rectangle
corners = [
    (-width/2, -height/2),  # top-left
    (width/2, -height/2),   # top-right
    (width/2, height/2),    # bottom-right
    (-width/2, height/2)    # bottom-left
]

# Rotate and translate each corner
rotated_corners = []
for x, y in corners:
    # Rotate
    rotated_x = x * math.cos(angle_rad) - y * math.sin(angle_rad)
    rotated_y = x * math.sin(angle_rad) + y * math.cos(angle_rad)
    # Translate to center
    rotated_x += center_x
    rotated_y += center_y
    rotated_corners.extend([rotated_x, rotated_y])

rect.create_polygon(rotated_corners, fill='red')

rect.pack()
root.mainloop()