import numpy as np
import math

# Sigmoid activation fxn [P = 1/(1+e^-z)], for z = bo+b1x1+......+bnxn

def sigmoid(z: float) -> float:
    result = 1/(1+np.exp(-z)) 
    return result