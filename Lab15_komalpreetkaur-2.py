"""
Program Name: Lab15_komalpreetkaur-2.py
Author: Komalpreet Kaur
Purpose: Generate and save two matplotlib plots showing the first 5 cubes
         and the first 5000 cubes.
Starter Code: None
Date: August 1, 2026
"""
import matplotlib.pyplot as plt

# -----------------------------
# Part 1: First 5 Cubes
# -----------------------------
x_values = [1, 2, 3, 4, 5]
y_values = [1, 8, 27, 64, 125]

plt.figure(figsize=(6, 4))
plt.plot(x_values, y_values, marker='o', linewidth=2, color='blue')
plt.title("First 5 Cubes")
plt.xlabel("Value")
plt.ylabel("Cube of Value")
plt.grid(True)

plt.savefig("cubes_5.png")
plt.close()

# -----------------