import numpy as np


def quotient_rule_derivative(g_coeffs: list, h_coeffs: list, x: float) -> float:
    """
    Compute the derivative of f(x) = g(x)/h(x) at point x using the quotient rule.
    
    Args:
        g_coeffs: Coefficients of numerator polynomial in descending order
        h_coeffs: Coefficients of denominator polynomial in descending order
        x: Point at which to evaluate the derivative
        
    Returns:
        The derivative value f'(x)
    """

    sum_g = 0
    diff_g = 0 
    len_g = len(g_coeffs) - 1
    for i in g_coeffs:
        sum_g += i * x**(len_g) 
        diff_g += i * len_g * x **(len_g - 1) if len_g > 0 else 0 
        len_g -= 1

    sum_h = 0
    diff_h = 0 
    len_h = len(h_coeffs) - 1
    for i in h_coeffs:
        sum_h += i * x**(len_h) 
        diff_h += i * len_h * x **(len_h - 1) if len_h > 0 else 0 
        len_h -= 1

    f = (sum_h * diff_g - sum_g * diff_h)/sum_h**2
    return f

    pass