import math
import random


def count_attacks(board):
    attacks = 0
    for i in range(7):
        for j in range(i + 1, 8):
            if board[i] == board[j] or abs(board[i] - board[j]) == abs(i - j):
                attacks += 1
    return attacks


def solve_8_queens(T_start=100.0, T_min=0.001, alpha=0.99):
    current = [random.randint(0, 7) for _ in range(8)]
    T = T_start

    while T > T_min:
        current_attacks = count_attacks(current)

        if current_attacks == 0:
            return current

        neighbor = current.copy()
        col = random.randint(0, 7)
        new_row = random.randint(0, 7)
        neighbor[col] = new_row

        neighbor_attacks = count_attacks(neighbor)
        delta_E = neighbor_attacks - current_attacks
        if delta_E < 0 or random.random() < math.exp(-delta_E / T):
            current = neighbor

        T = T * alpha

    return "No solution found, try restarting"


if __name__ == "__main__":
    result = solve_8_queens()
    print("Result:", result)

    if isinstance(result, list):
        print("\nBoard:")
        for row in range(8):
            print(" ".join("Q" if result[col] == row else "." for col in range(8)))