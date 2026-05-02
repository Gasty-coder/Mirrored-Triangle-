# Number of rows
rows = 20

for i in range(1, rows + 1):
    # Print spaces first (to shift stars to the right)
    print(" " * (rows - i), end="")
    
    # Print stars
    print("*" * i)