import numpy as np

def gradient_direction_magnitude(gradient: list) -> dict:
    """
    Calculate the magnitude and direction of a gradient vector.
    
    Args:
        gradient: A list representing the gradient vector
    
    Returns:
        Dictionary containing:
        - magnitude: The L2 norm of the gradient
        - direction: Unit vector in direction of steepest ascent
        - descent_direction: Unit vector in direction of steepest descent
    """
    g=np.array(gradient)
    m=np.sqrt(np.sum(g**2))
    if m!=0:
        d=g/m
    else:
        d=np.zeros_like(g)
    dd=-d
    return {'magnitude': m, 'direction': d, 'descent_direction': dd}
    # Your code here
    pass