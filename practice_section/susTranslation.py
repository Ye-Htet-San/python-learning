import numpy as np
import matplotlib.pyplot as plt

def translate_2d(shape, translation):
    return shape + translation


# # def plot_shape(shape, label,format_str):

def plot_shape(shape, label, format_str):
    plt.plot(shape[:, 0], shape[:, 1], format_str, label=label)
    
    # Connect the points in the order: 1st, 2nd, 4th, 3rd, 1st
    plt.plot([shape[0, 0], shape[1, 0], shape[3, 0], shape[2, 0], shape[0, 0]],
             [shape[0, 1], shape[1, 1], shape[3, 1], shape[2, 1], shape[0, 1]], format_str)
    


def get_input():
    num_points = int(input("Enter the number of points in the shape: "))
    shape = np.zeros((num_points, 2))
    for i in range(num_points):
        shape[i, 0] = float(input(f"Enter x-coordinate for point {i + 1}: "))
        shape[i, 1] = float(input(f"Enter y-coordinate for point {i + 1}: "))
    return shape

def main():
    # Get the original shape
    original_shape = get_input()

    # Get the first translation vector
    translation_1 = np.array([float(input("Enter the first translation in the X-axis: ")),
                              float(input("Enter the first translation in the Y-axis: "))])

    # Perform the first translation
    translated_shape_1 = translate_2d(original_shape, translation_1)

    # Get the second translation vector
    translation_2 = np.array([float(input("Enter the second translation in the X-axis: ")),
                              float(input("Enter the second translation in the Y-axis: "))])

    # Perform the second translation
    translated_shape_2 = translate_2d(translated_shape_1, translation_2)

     # Display the original and translated shapes
    print("Original Shape:")
    print(original_shape)

    print("\nTranslated Shape after 1st Translation:")
    print(translated_shape_1)

    print("\nTranslated Shape after 2nd Translation:")
    print(translated_shape_2)

    # Plot the original and translated shapes
    plt.figure(figsize=(8, 8))

    plot_shape(original_shape, label='Original Shape',format_str='bo-')
    plot_shape(translated_shape_1, label='Translated Shape after 1st Translation',format_str='rx-')
    plot_shape(translated_shape_2, label='Translated Shape after 2nd Translation',format_str='rx-')

     # Set aspect ratio to be equal
    plt.axis('equal')

    plt.title("Shape Translation")
    plt.xlabel("X-axis")
    plt.ylabel("Y-axis")
    plt.legend()
    plt.grid(True)
    plt.show()

if __name__ == "__main__":
    main()
