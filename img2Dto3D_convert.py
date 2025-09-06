import cv2
import numpy as np
from stl import mesh

# Read image in grayscale
img = cv2.imread("myHome.png", cv2.IMREAD_GRAYSCALE)

img = 255 - img  # Invert colors for height mapping
# img = np.diff(img, axis=0, prepend=0)  # Edge detection for height variation

rows, cols = img.shape

# Scale z-axis (height)
scale = 1
Z = img * scale  

# Create vertices
X, Y = np.meshgrid(np.arange(cols), np.arange(rows))
vertices = np.column_stack((X.ravel(), Y.ravel(), Z.ravel()))

# Create faces (two triangles per pixel square)
faces = []
for i in range(rows - 1):
    for j in range(cols - 1):
        v1 = i * cols + j
        v2 = v1 + 1
        v3 = v1 + cols
        v4 = v3 + 1
        faces.append([v1, v2, v3])
        faces.append([v2, v4, v3])

faces = np.array(faces)

# Create STL mesh
house_mesh = mesh.Mesh(np.zeros(faces.shape[0], dtype=mesh.Mesh.dtype))
for i, f in enumerate(faces):
    for j in range(3):
        house_mesh.vectors[i][j] = vertices[f[j], :]

# Save to STL
house_mesh.save("myHome_3D.stl")
print("STL file exported as myHome_3D.stl")
