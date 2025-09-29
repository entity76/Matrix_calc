import numpy as np

def take_matrix():
    rows, cols = map(int, input("\nEnter rows and columns of matrix: \n").split())
    print(f"\nEnter the matrix of {rows} x {cols} :")
    matrix = [list(map(float, input().split())) for _ in range(rows)] 
    return np.array(matrix)

print("\n************Matrix Calculator, Made by YASH!!************")

while True:
    print("\n1. Add\n2. Substract\n3. Multiply\n4. Transpose\n5. Inverse\n6. Determiinant\n7. Leave Calc")
    choice = input("Choose your choice: ")

    if choice == "7":
        print("Thanks for using!!")
        break

    elif choice == "1":
        print("Enter matrix A: \n")
        A = take_matrix()
        print("Enter matrix B: \n")
        B = take_matrix()

        print("sum of A and B is : \n", A + B)

    elif choice == "2":
        print("Enter matrix A: \n")
        A = take_matrix()
        print("Enter matrix B: \n")
        B = take_matrix()

        print("Diff of A and B is : \n", A - B)

    elif choice == "3":
        print("Enter matrix A: \n")
        A = take_matrix()
        print("Enter matrix B: \n")
        B = take_matrix()

        print(f"Multiplication of A and B is \n{np.dot(A,B)}")

    elif choice == "4":
        #print("\nEnter matrix A:")
        A = take_matrix()

        print(f"Transpose of matrix A is \n{A.transpose()}")

    elif choice == "5":
        #print("\nEnter matrix A:")
        A = take_matrix()
        if A.shape[0] == A.shape[1]:
            try:
                print(f"Inverse of a matrix A is \n{np.linalg.inv(A)}")
            except np.linalg.LinAlgError:
                print("Matrix is singular, no inverse exist")
        else:
            print("Matrix must be square")

    elif choice == "6":
        #print("\nEnter matrix A:")
        A = take_matrix()
        if A.shape[0] == A.shape[1]:
            print(f"Determinat of A is: \n{np.linalg.det(A)}")
        else:
            print("Matrix must be sqaure")
            
    else:
        print("\nInvalid choice!!")
