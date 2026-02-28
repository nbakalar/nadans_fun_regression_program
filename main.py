# this code does "nadan regression" to find the
# nth degree polynomial that best fits the data 
# (2 - D for now)

# nadan regression for a degree n polynomial 
# determines coefficients by first determining the
# linear coefficient by using linear regression,
# keeping this coefficient on x and then determining
# the coefficient on x^2 similarly, and so on
# until x^n.
# the constant term is so that the 
# polynomial goes through the mean of the data points

import matplotlib.pyplot as plt
import numpy as np
import random

def mean(lst):
    total = [0, 0]
    for i in range(len(lst)):
        total[0] += lst[i][0]
        total[1] += lst[i][1]
    return (total[0] / len(lst), total[1] / len(lst))

# requires line of best to be
# a non-vertical line
def compute_a(data, data_mean):
    numerator = 0
    denominator = 0
    for point in data:
        numerator += (data_mean[0] - point[0]) * (data_mean[1] - point[1])
        denominator += (data_mean[0] - point[0]) ** 2
    
    if denominator == 0:
        return 0
    else:
        return numerator / denominator

def linear_regression(data):
    data_mean = mean(data)
    a = compute_a(data, data_mean)
    b = data_mean[1] - a * data_mean[0]
    return a, b

def polynomial_regression(data, degree):
    return "dih"

def gen_ran_data(num_points, x_lower, x_upper, y_lower, y_upper):
    data = []
    for _ in range(num_points):
        x = random.uniform(x_lower, x_upper)
        y = random.uniform(y_lower, y_upper)
        data.append((x, y))
    return data

def main():
    if __name__ == "__main__":
        x = np.linspace(-10, 10)
        data = gen_ran_data(100, -10, 10, 5, 6)
        a, b = linear_regression(data)
        plt.plot([point[0] for point in data], [point[1] for point in data], 'o')
        plt.plot(x, a * x + b)
        plt.show()

main()