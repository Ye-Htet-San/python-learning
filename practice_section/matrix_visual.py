import numpy as np
from fractions import Fraction
import matplotlib.pyplot as plt

# Function to take matrix input from the user
def input_matrix(rows, cols):
    """Accepts a matrix from the user with specified rows and columns."""
    print(f"Enter the elements of the ({rows} x {cols}) matrix row by row (separated by spaces):")
    matrix = []
    for i in range(rows):
        while True:
            try:
                row = input(f"Row {i + 1}: ").strip()
                if row == "":
                    print("Input cannot be empty. Please enter the row values.")
                    continue
                row_list = list(map(float, row.split()))
                if len(row_list) != cols:
                    raise ValueError(f"Each row must have exactly {cols} elements.")
                matrix.append(row_list)
                break
            except ValueError as e:
                print(f"Invalid input. {e}. Please enter {cols} numbers for this row.")
    return np.array(matrix)

# Function to display matrix with fractional elements
def display_matrix_as_fractions(matrix):
    """Converts and displays the matrix elements as fractions."""
    print("\nMatrix in Fractional Form:")
    for row in matrix:
        print(" ".join([str(Fraction(el).limit_denominator()) for el in row]))

# Function to visualize matrix transformation
def visualize_matrix_transformation(original_matrix, inverse_matrix):
    """Visualizes the effect of a matrix and its inverse on basis vectors."""
    origin = np.zeros((2,))  # Origin point
    basis_vectors = np.identity(2)  # Basis vectors: [1, 0], [0, 1]

    # Transform basis vectors using the original and inverse matrices
    transformed_by_original = original_matrix @ basis_vectors.T
    transformed_by_inverse = inverse_matrix @ basis_vectors.T

    # Plot setup
    plt.figure(figsize=(8, 8))
    plt.axhline(0, color="black", linewidth=0.5)
    plt.axvline(0, color="black", linewidth=0.5)
    plt.grid(color='gray', linestyle='--', linewidth=0.5)
    plt.xlim(-2, 2)
    plt.ylim(-2, 2)

    # Original vectors
    for i in range(basis_vectors.shape[0]):
        plt.quiver(
            *origin, *basis_vectors[i], color="blue", angles="xy", scale_units="xy", scale=1, label="Basis Vectors"
        )

    # Transformed by original matrix
    for i in range(transformed_by_original.shape[1]):
        plt.quiver(
            *origin,
            *transformed_by_original[:, i],
            color="green",
            angles="xy",
            scale_units="xy",
            scale=1,
            label="Transformed by Original Matrix"
        )

    # Transformed by inverse matrix
    for i in range(transformed_by_inverse.shape[1]):
        plt.quiver(
            *origin,
            *transformed_by_inverse[:, i],
            color="red",
            angles="xy",
            scale_units="xy",
            scale=1,
            label="Transformed by Inverse Matrix"
        )

    plt.title("Matrix Transformation: Original vs Inverse")
    plt.legend(loc="upper left")
    plt.show()

# Main function to control the program
def main():
    try:
        # Input section for matrix dimensions
        rows = int(input("Enter the number of rows: "))
        cols = int(input("Enter the number of cols: "))
        
        # Ensure the matrix is square for inversion
        if rows != cols:
            raise ValueError("The matrix must be square for inversion (i.e., rows = cols).")

        # Input the matrix
        user_matrix = input_matrix(rows, cols)
        print("\nYour Matrix:")
        print(user_matrix)

        # Check determinant for invertibility
        determinant = np.linalg.det(user_matrix)
        print(f"\nDeterminant: {determinant:.2f}")

        if determinant == 0:
            print("The matrix is not invertible. Cannot visualize transformation.")
        else:
            # Calculate the inverse
            inverse_matrix = np.linalg.inv(user_matrix)
            print("\nInverse of the Matrix:")
            display_matrix_as_fractions(inverse_matrix)

            # Visualize transformations
            visualize_matrix_transformation(user_matrix, inverse_matrix)

    except ValueError as e:
        print(f"Input Error: {e}")
    except Exception as e:
        print(f"An error occurred: {e}")

# Entry point of the script
if __name__ == "__main__":
    main()
