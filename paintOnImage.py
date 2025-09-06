import cv2
import numpy as np
import matplotlib.pyplot as plt

originalMatrix = np.array([[2], [4]])
angle = 45

rotationMatrix = np.array([[np.cos(np.deg2rad(angle)), -np.sin(np.deg2rad(angle))], [np.sin(np.deg2rad(angle)), np.cos(np.deg2rad(angle))]])

transformedMatrix = rotationMatrix @ originalMatrix # @ is matrix multiplication

print(originalMatrix)
print(transformedMatrix)
print(rotationMatrix)

plt.plot(originalMatrix[0], originalMatrix[1], 'ro')
plt.plot(transformedMatrix[0], transformedMatrix[1], 'bo')
plt.show()

plt.figure(figsize=(5, 5))
plt.title('Rotation of a point')
plt.xlabel('x')
plt.ylabel('y')
plt.grid(True)
plt.axis('equal')

for newAngle in range(0, 360, 5):
    rotationMatrix = np.array([[np.cos(np.deg2rad(newAngle)), -np.sin(np.deg2rad(newAngle))], [np.sin(np.deg2rad(newAngle)), np.cos(np.deg2rad(newAngle))]])
    transformedMatrix = rotationMatrix @ originalMatrix
    plt.plot(transformedMatrix[0], transformedMatrix[1], 'bo', markersize=5)

plt.show()


