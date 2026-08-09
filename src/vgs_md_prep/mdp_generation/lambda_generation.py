def normalize_lambdas(lambdas: list[float]) -> list[float]:
    """sorts and normalizes lambda steps so they are between 0 and 1.

    Args:
        lambdas (list[float]): A list of lambda steps.

    Returns:
        list[float]: the sorted and normalized list of lambda steps
    """
    b = min(lambdas)
    lambdas = [i - b for i in lambdas]
    m = max(lambdas)
    lambdas = [i / m for i in lambdas]
    return sorted(lambdas)


def generate_linear_lambdas(num_lambdas: int) -> list[float]:
    """Generates a list of lambda steps that are linearly spaced from 0 to 1.

    Args:
        num_lambdas (int): The number of steps going from 0 to 1

    Returns:
        list[float]: The list of linearly spaced, normalized lambda steps
    """
    lambdas = [i for i in range(num_lambdas)]
    return normalize_lambdas(lambdas)


def merge_lambdas(
    first_lambdas: list[float], second_lambdas: list[float]
) -> tuple[list[float], list[float]]:
    """Merges two sets of lambda steps so the first happens first and the second happens second

    Args:
        first_lambdas (list[float]): The first set of lambda steps
        second_lambdas (list[float]): The second set of lambda steps

    Returns:
        tuple[list[float],list[float]]: A tuple of lambda steps where the first item corresonds to the first lambda steps input and the second corresponds to a second set of lambda steps input.
    """

    # Subtract 1 from the sum of lengths to account for overlap of 1 and 0 on ends
    # list_1 = [0,.5,1]
    # list_2 = [0,.25,.75,1]
    # returned_list1 = [0, .5 , 1 ,   1 ,   1 , 1]
    # returned_list2 = [0,  0 , 0 , .25 , .75 , 1]
    #                           A
    #                           |
    #            This loverlap needs to only happen once.
    merged_length = len(first_lambdas) + len(second_lambdas) - 1

    merged_first = [1 for _ in range(merged_length)]
    for index, value in enumerate(first_lambdas):
        merged_first[index] = value

    merged_second = [0 for _ in range(merged_length)]
    for index, value in enumerate(second_lambdas):
        merged_second[index + len(first_lambdas) - 1] = value

    return (merged_first, merged_second)


def lambdas_to_string(lambda_steps: list[float]) -> str:
    """Returns lambda_steps as a string.

    Args:
        lambda_steps (list[float]): The list of lambda_steps.

    Returns:
        str: the space seperated lambda steps.
    """
    return " ".join([f"{i:.3f}" for i in lambda_steps])


class lambda_step_object:
    def __init__(self, lambda_steps: list[float]):
        self.lambda_steps = lambda_steps

    @classmethod
    def linear_lambdas(cls, num_steps):
        lambdas = [i / (num_steps - 1) for i in range(num_steps)]
        return cls(lambdas)

    def normalize(self) -> None:
        new_zero = min(self.lambda_steps)
        lambda_range = max(self.lambda_steps) - min(self.lambda_steps)
        self.lambda_steps = sorted(
            [(i - new_zero) / lambda_range for i in self.lambda_steps]
        )
        return self.lambda_steps

    def extend_right(self, num_extend):
        new_length = len(self.lambda_steps) + num_extend
        new_lambdas = [1 for _ in range(new_length)]
        for index, value in enumerate(self.lambda_steps):
            new_lambdas[index] = value
        self.lambda_steps = new_lambdas
        return self.lambda_steps

    def extend_left(self, num_extend):
        new_length = len(self.lambda_steps) + num_extend
        new_lambdas = [0 for _ in range(new_length)]
        for index, value in enumerate(self.lambda_steps):
            new_lambdas[index + num_extend] = value
        self.lambda_steps = new_lambdas
        return self.lambda_steps

    def balence(self, second_lambdas: "lambda_step_object"):
        new_lengths = len(second_lambdas) + len(self) - 1
        self.extend_right(new_lengths - len(self))
        second_lambdas.extend_left(new_lengths - len(second_lambdas))
        return new_lengths

    def __str__(self):
        return " ".join([f"{i:.3f}" for i in self.lambda_steps])

    def __len__(self):
        return len(self.lambda_steps)
