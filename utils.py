import math

def format_duration(ms):
    """
    Formats a duration in milliseconds as a short human-readable string.
    
    Args:
        ms (float or int): The duration in milliseconds.
        
    Returns:
        str: A short human-readable string representation of the duration.
    """
    if ms is None:
        raise TypeError("Duration cannot be None")
    if not isinstance(ms, (int, float)):
        raise TypeError("Duration must be an integer or a float")
    if math.isnan(ms):
        raise ValueError("Duration cannot be NaN")
    if math.isinf(ms):
        raise ValueError("Duration cannot be infinite")
        
    if abs(ms) >= 1000:
        seconds = ms / 1000.0
        val_str = f"{seconds:.3f}"
        if "." in val_str:
            val_str = val_str.rstrip("0").rstrip(".")
        return f"{val_str} s"
    else:
        val_str = f"{ms:.3f}"
        if "." in val_str:
            val_str = val_str.rstrip("0").rstrip(".")
        return f"{val_str} ms"
