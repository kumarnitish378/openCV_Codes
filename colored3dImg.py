# Read image and plot colored 3D surface using RGB colors for facecolors.
import cv2
import numpy as np
import matplotlib.pyplot as plt

# Load image (BGR)
img_bgr = cv2.imread('myHome.png')
if img_bgr is None:
    raise FileNotFoundError("myHome.png")

# Convert to RGB for plotting
img_rgb = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2RGB)

# Create height (Z) using grayscale (intensity)
img_gray = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY).astype(np.float32)

rows, cols = img_gray.shape
X, Y = np.meshgrid(np.arange(cols), np.arange(rows))

# Normalize colors to [0,1] and reshape to match surface facecolors requirement
colors = img_rgb / 255.0

# Plot
fig = plt.figure(figsize=(10, 7))
ax = fig.add_subplot(projection='3d')
ax.plot_surface(X, Y, img_gray, facecolors=colors, rstride=1, cstride=1, linewidth=0, antialiased=False)

ax.set_xlabel('X (cols)')
ax.set_ylabel('Y (rows)')
ax.set_zlabel('Height (intensity)')
ax.set_title('Colored 3D Surface from RGB image')

# Improve view angle
ax.view_init(elev=60, azim=225)

plt.show()
