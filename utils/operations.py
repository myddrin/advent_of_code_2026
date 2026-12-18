def mult[T](*values: T) -> T:
    score = 1
    for value in values:
        score *= value
    return score
