import math
import numpy as np
import matplotlib.pyplot as plt

from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures

angle = []
Range = []

for i in range(0,91):

    a = math.radians(i)

    r = (20**2 * math.sin(2*a))/10

    angle.append(i)
    Range.append(r)

x = np.array(angle).reshape(-1,1)
y = np.array(Range)

# Polynomial conversion
poly = PolynomialFeatures(degree=4)

x_poly = poly.fit_transform(x)

# Model
model = LinearRegression()

model.fit(x_poly, y)

# Prediction
prediction = model.predict(x_poly)

# Plot
plt.plot(angle, Range, label="Real Values")

plt.plot(angle, prediction, label="Polynomial ML")

plt.xlabel("Angle")
plt.ylabel("Range")

plt.legend()



test = np.array([[67]])

test_poly = poly.transform(test)

prediction_90 = model.predict(test_poly)

print("Predicted value at 90° =", prediction_90)
plt.show()