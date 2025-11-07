import matplotlib.pyplot as plt

# Simple data
x = [1, 2, 3, 4, 5]
y = [2, 4, 6, 8, 10]

# 1. Just markers (red dots)
plt.figure(1)
plt.plot(x, y, 'ro')  # 'ro' means: r=red, o=circle marker, no line
plt.title("Red Dots: 'ro'")
plt.grid(True)
plt.show()

# 2. Line with markers (blue squares connected by solid line)
plt.figure(2)
plt.plot(x, y, 'bs-')  # 'bs-' means: b=blue, s=square marker, -=solid line
plt.title("Blue Squares with Line: 'bs-'")
plt.grid(True)
plt.show()

# 3. Just line (green dashed)
plt.figure(3)
plt.plot(x, y, 'g--')  # 'g--' means: g=green, --=dashed line, no marker
plt.title("Green Dashed Line: 'g--'")
plt.grid(True)
plt.show()

# 4. Multiple plots with different fmt
plt.figure(4)
plt.plot(x, y, 'ro-', label='Red circles')     # Red circles with line
plt.plot(x, [i*2 for i in y], 'b^:', label='Blue triangles')  # Blue triangles with dotted line
plt.plot(x, [i/2 for i in y], 'gs--', label='Green squares')  # Green squares with dashed line
plt.legend()
plt.title("Multiple fmt styles")
plt.grid(True)
plt.show()