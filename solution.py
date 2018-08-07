def sort_values(values):
    """Grow a sorted prefix by shifting larger predecessors to the right."""
    for i in range(1, len(values)):
        item = values[i]
        j = i
        while j and values[j - 1] > item:
            values[j] = values[j - 1]
            j -= 1
        values[j] = item
