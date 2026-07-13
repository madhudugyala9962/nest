# Write a Python script that uses nested for loops to print a 5x5 grid of asterisks (*) and dots (.), alternating between the two in a checkerboard pattern.
# The outer loop should control the rows of the grid, and the inner loop should control the columns.
# Ensure the pattern starts with an asterisk in the top-left corner and alternates correctly throughout the grid.
# Include comments in your code to explain the purpose of each section and how the nested loops achieve the desired pattern.
for row in range(5):  # Outer loop for rows
    for col in range(5):  # Inner loop for columns
        # Check if the sum of the current row and column indices is even
        if (row + col) % 2 == 0:
            print('*', end=' ')  # Print an asterisk for even sums
        else:
            print('.', end=' ')  # Print a dot for odd sums
    print()  # Move to the next line after finishing a row 