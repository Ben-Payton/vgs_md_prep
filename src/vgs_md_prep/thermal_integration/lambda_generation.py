
def normalize_lambdas(lambdas:list[float]) -> list[float]:
    """sorts and normalizes lambda steps so they are between 0 and 1.

    Args:
        lambdas (list[float]): A list of lambda steps.

    Returns:
        list[float]: the sorted and normalized list of lambda steps
    """
    b = min(lambdas)
    lambdas = [i - b for i in lambdas]
    m = max(lambdas)
    lambdas = [i/m for i in lambdas]
    return sorted(lambdas)


def generate_linear_lambdas(num_lambdas:int) -> list[float]:
    """Generates a list of lambda steps that are linearly spaced from 0 to 1.

    Args:
        num_lambdas (int): The number of steps going from 0 to 1

    Returns:
        list[float]: The list of linearly spaced, normalized lambda steps
    """
    lambdas = [i for i in range(num_lambdas)]
    return normalize_lambdas(lambdas)

def merge_lambdas(first_lambdas:list[float],second_lambdas:list[float]) -> tuple[list[float],list[float]]:
    """Merges two sets of lambda steps so the first happens first and the second happens second

    Args:
        first_lambdas (list[float]): The first set of lambda steps
        second_lambdas (list[float]): The second set of lambda steps

    Returns:
        tuple[list[float],list[float]]: A tuple of lambda steps where the first item corresonds to the first lambda steps input and the second corresponds to a second set of lambda steps input.
    """
    pass