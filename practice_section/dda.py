import matplotlib.pyplot as plt


def round_up(value1, value2):
    result1 = int(value1 + 0.5)
    result2 = int(value2 + 0.5)
    return result1, result2


def draw_line(x1, y1, x2, y2):
    dx = x2 - x1
    dy = y2 - y1

    steps = max(abs(dx), abs(dy))  # max(3, 6) = 6

    x_increment = dx /float(steps)
    y_increment = dy /float(steps)

    x, y = x1, y1
    points = []
    

    for i in range(steps):
        
        x += x_increment
        y += y_increment

        # round for half number 
        rounded_x, rounded_y = round_up(x, y) 

        points.append((rounded_x, rounded_y))

    
    return points

# Example usage
x1, y1 = 10,20
x2, y2 = 20,35
line_points = draw_line(x1, y1, x2, y2)
print(line_points)


# Plotting the line
x_values, y_values = zip(*line_points)
plt.plot(x_values, y_values, marker='o')
plt.title('DDA Line Drawing Algorithm')
plt.xlabel('X-axis')
plt.ylabel('Y-axis')
plt.grid(True)
plt.show()
