import numpy as np

def linear_regression_gradient_descent(X: np.ndarray, y: np.ndarray, alpha: float, iterations: int) -> np.ndarray:
    """
    Perform linear regression using gradient descent.

    Args:
        X: Feature matrix of shape (m, n) where first column is all ones (for intercept)
        y: Target vector of shape (m,)
        alpha: Learning rate
        iterations: Number of gradient descent iterations
    
    Returns:
        Learned weights as a 1D array of shape (n,)
    """

    #(Initialize input:X output:Y and weights:thera, given alpha and iterarions/epochs -> predictions = X@theta -> error = predictons - y -> gradient = factor * (X.T@error) -> theta = theta - alpha*gradient -> return theta)

    m, n = X.shape
    y = y.reshape(-1, 1)  # Ensure y is a column vector
    theta = np.zeros((n, 1))  # Initialize weights to zeros

    for i in range(iterations):
        predictions = X @ theta
        error = predictions - y
        gradient = (1/m) * (X.T @ error)
        theta = theta - alpha * gradient

    # Your code here: implement gradient descent

    return theta.flatten()