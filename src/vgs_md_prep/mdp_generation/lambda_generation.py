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

    def balance(self, second_lambdas: "lambda_step_object"):
        new_lengths = len(second_lambdas) + len(self) - 1
        self.extend_right(new_lengths - len(self))
        second_lambdas.extend_left(new_lengths - len(second_lambdas))
        return new_lengths

    def __str__(self):
        return " ".join([f"{i:.3f}" for i in self.lambda_steps])

    def __len__(self):
        return len(self.lambda_steps)
