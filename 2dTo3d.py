import cv2
import matplotlib.pyplot as plt
import numpy as np
from stl import mesh

def plot_3d_surface(img, scale=0.2):
    """Show 3D surface plot of grayscale image."""
    rows, cols = img.shape
    X, Y = np.meshgrid(np.arange(cols), np.arange(rows))
    Z = img * scale

    fig = plt.figure()
    ax = fig.add_subplot(projection='3d')
    ax.plot_surface(X, Y, Z, cmap="viridis")

    ax.set_xlabel('X axis (cols)')
    ax.set_ylabel('Y axis (rows)')
    ax.set_zlabel('Pixel intensity')
    plt.show()

def save_as_stl(img, filename="output.stl", scale=0.2):
    """Convert grayscale image to STL mesh and save."""
    rows, cols = img.shape
    X, Y = np.meshgrid(np.arange(cols), np.arange(rows))
    Z = img * scale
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
    stl_mesh = mesh.Mesh(np.zeros(faces.shape[0], dtype=mesh.Mesh.dtype))
    for i, f in enumerate(faces):
        for j in range(3):
            stl_mesh.vectors[i][j] = vertices[f[j], :]

    stl_mesh.save(filename)
    print(f"STL file exported as {filename}")


# ---------- MAIN ----------
if __name__ == "__main__":
    # Read image in grayscale
    img = cv2.imread("rajan.png", cv2.IMREAD_GRAYSCALE)

    # Show 3D surface plot
    plot_3d_surface(img, scale=0.2)

    # Export to STL
    save_as_stl(img, filename="myHome_3D.stl", scale=0.2)
