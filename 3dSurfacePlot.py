import matplotlib.pyplot as plt
import numpy as np

fig = plt.figure()
ax = fig.add_subplot(projection='3d')

# Create the mesh in polar coordinates and compute corresponding Z.
r = np.linspace(1, 5, 50)
p = np.linspace(1, 5, 50)
R, P = np.meshgrid(r, p)
# Z = ((R**2 - 1)**2)
Z = np.ones(R.shape) - 1/(R**2)
# Z = np.sin(R)

# Express the mesh in the cartesian system.
# X, Y = R*np.cos(P), R*np.sin(P)

# print(X.shape)
# print(Y.shape)
# print(Z.shape)

print(R)
print(P)
print(Z)

# print(X)
# Plot the surface.
ax.plot_surface(R, P, Z, cmap="viridis")

# Tweak the limits and add latex math labels.
ax.set_zlim(0, 1)
ax.set_xlabel(r'$\phi_\mathrm{real}$')
ax.set_ylabel(r'$\phi_\mathrm{im}$')
ax.set_zlabel(r'$V(\phi)$')

plt.show()