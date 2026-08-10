from vgs_md_prep.mdp_generation.lambda_generation import (
    lambda_step_object,
)


def test_lambda_normalization():
    "Tests that lambda normalization works"
    assert [0, 0.5, 1] == lambda_step_object([-1, 0, 1]).normalize()
    assert [0, 0.5, 1] == lambda_step_object([0, -1, 1]).normalize()
    assert [0, 0.5, 1] == lambda_step_object([1, 2, 3]).normalize()


def test_linear_lambda_generation():
    "Tests that the generate linear lambdas generates the correct lambda steps"
    assert [0, 0.5, 1] == lambda_step_object.linear_lambdas(3).lambda_steps
    assert [0, 0.25, 0.5, 0.75, 1] == lambda_step_object.linear_lambdas(5).lambda_steps


def test_extend_right():
    "Tests if lambda objects can successfully add the correct number of ones."
    a = lambda_step_object.linear_lambdas(3)
    a.extend_right(4)
    assert a.lambda_steps == [0, 0.5, 1, 1, 1, 1, 1]


def test_extend_left():
    "Tests if lambda objects can successfully add the correct number of zeros."
    a = lambda_step_object.linear_lambdas(3)
    a.extend_left(4)
    assert a.lambda_steps == [0, 0, 0, 0, 0, 0.5, 1]


def test_balance_lambdas():
    "Tests that lambdas get balanced correctly"
    initial_lambdas_one = lambda_step_object([0, 0.25, 0.5, 0.75, 1])  # len == 5
    initial_lambdas_two = lambda_step_object([0, 0.33, 0.66, 1])  # len == 4
    initial_lambdas_one.balance(initial_lambdas_two)
    resulting_lambdas_one = [0, 0.25, 0.5, 0.75, 1, 1, 1, 1]  # len = 8
    resulting_lambdas_two = [0, 0, 0, 0, 0, 0.33, 0.66, 1]  # len = 8
    assert resulting_lambdas_one == initial_lambdas_one.lambda_steps
    assert resulting_lambdas_two == initial_lambdas_two.lambda_steps


def test_lambda_strings():
    "tests that lambda_step_objects get formatted correctly as strings"
    a = lambda_step_object.linear_lambdas(3)
    b = lambda_step_object.linear_lambdas(5)
    assert f"{a}" == "0.000 0.500 1.000"
    assert f"{b}" == "0.000 0.250 0.500 0.750 1.000"
