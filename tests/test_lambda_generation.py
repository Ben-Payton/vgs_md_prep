from vgs_md_prep.thermal_integration.lambda_generation import normalize_lambdas, generate_linear_lambdas, merge_lambdas

def test_lambda_normalization():
    "Tests that lambda normalization works"
    assert [0,.5,1] == normalize_lambdas([-1,0,1])
    assert [0,.5,1] == normalize_lambdas([0,-1,1])
    assert [0,.5,1] == normalize_lambdas([1,2,3])

def test_linear_lambda_generation():
    "Tests that the generate linear lambdas generates the correct lambda steps"
    assert [0,.5,1] == generate_linear_lambdas(3)
    assert [0,.25,.5,.75,1] == generate_linear_lambdas(5)


def test_merge_lambdas():
    "Tests that lambdas get merged correctly"
    initial_lambdas_one = [0,.25,.5,.75,1] # len == 5
    initial_lambdas_two = [0,.33,.66,1] # len == 4
    resulting_lambdas_one = [0,.25,.5,.75,1,  1,  1,1] # len = 7
    resulting_lambdas_two = [0,  0, 0,  0,0,.33,.66,1] # len = 7
    assert (resulting_lambdas_one,resulting_lambdas_two) == merge_lambdas(initial_lambdas_one,initial_lambdas_two)