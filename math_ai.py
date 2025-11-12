# Powerful Math AI - Error-Proof Version
import sympy as sp
import matplotlib.pyplot as plt

def main():
    print("=== Welcome to Math AI ===")
    print("Capabilities: Solve, Simplify, Factor, Derivative, Integrate, Plot\n")

    x = sp.symbols('x')  # Define main variable

    while True:
        print("\nChoose an action:")
        print("1. Solve equation")
        print("2. Simplify expression")
        print("3. Factor expression")
        print("4. Derivative")
        print("5. Integrate")
        print("6. Plot function")
        print("7. Exit")

        choice = input("Enter choice (1-7): ")

        if choice == '1':
            expr = input("Enter equation (e.g., 2*x + 3 = 7): ")
            if "=" not in expr:
                print("Error: Equation must include '='. Example: 2*x + 3 = 7")
                continue
            try:
                lhs, rhs = expr.split("=")
                equation = sp.Eq(sp.sympify(lhs), sp.sympify(rhs))
                solution = sp.solve(equation, x)
                print(f"Solution: {solution}")
            except Exception as e:
                print(f"Error in solving equation: {e}")

        elif choice == '2':
            expr = input("Enter expression to simplify: ")
            try:
                simplified = sp.simplify(expr)
                print(f"Simplified: {simplified}")
            except Exception as e:
                print(f"Error in simplifying: {e}")

        elif choice == '3':
            expr = input("Enter expression to factor: ")
            try:
                factored = sp.factor(expr)
                print(f"Factored: {factored}")
            except Exception as e:
                print(f"Error in factoring: {e}")

        elif choice == '4':
            expr = input("Enter expression to differentiate: ")
            try:
                derivative = sp.diff(expr, x)
                print(f"Derivative: {derivative}")
            except Exception as e:
                print(f"Error in differentiation: {e}")

        elif choice == '5':
            expr = input("Enter expression to integrate: ")
            try:
                integral = sp.integrate(expr, x)
                print(f"Integral: {integral} + C")
            except Exception as e:
                print(f"Error in integration: {e}")

        elif choice == '6':
            expr = input("Enter function to plot (e.g., x**2 + 3*x): ")
            try:
                func = sp.lambdify(x, sp.sympify(expr), modules=['numpy'])
                import numpy as np
                x_vals = np.linspace(-10, 10, 400)
                y_vals = func(x_vals)
                plt.plot(x_vals, y_vals)
                plt.title(f"Plot of {expr}")
                plt.grid(True)
                plt.show()
            except Exception as e:
                print(f"Error in plotting: {e}")

        elif choice == '7':
            print("Goodbye!")
            break

        else:
            print("Invalid choice! Please enter a number from 1 to 7.")

if __name__ == "__main__":
    main()
