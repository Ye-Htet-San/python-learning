import numpy as np

# Function to take matrix input from the user
def input_matrix(rows, cols):
    """Accepts a matrix from the user with specified rows and columns."""
    print(f"Enter the elements of the ({rows} x {cols}) matrix row by row (separated by spaces):")
    matrix = []
    for i in range(rows):
        while True:
            try:
                row = input(f"Row {i + 1}: ").strip()  # Get the row as a string
                if row == "":  # Check for empty row input
                    print("Input cannot be empty. Please enter the row values.")
                    continue

                # Convert it into a list of floats and check that the length matches the columns
                row_list = list(map(float, row.split()))  # Split string by spaces and convert to float
                
                if len(row_list) != cols:
                    raise ValueError(f"Each row must have exactly {cols} elements.")
                matrix.append(row_list)
                break  # Exit the while loop after valid input
            
            except ValueError as e:
                print(f"Invalid input. {e}. Please enter {cols} numbers for this row.")
    return np.array(matrix)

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
            print("The matrix is not invertible.")
        else:
            # Calculate the inverse
            inverse_matrix = np.linalg.inv(user_matrix)
            print("\nInverse of the Matrix:")
            print(inverse_matrix)

        # Calculate the transpose
        transpose_matrix = user_matrix.T
        print("\nTranspose of the Matrix:")
        print(transpose_matrix)

    except ValueError as e:
        print(f"Input Error: {e}")
    except Exception as e:
        print(f"An error occurred: {e}")

# Entry point of the script
if __name__ == "__main__":
    main()
