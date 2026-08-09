from vgs_md_prep.mdp_generation.mdp_file_creation import mdp_file_settings
from vgs_md_prep.mdp_generation.lambda_generation import lambda_step_object


def test_mdp_setting_creation():
    "Tests that mdp_file_settings object takes arguments correctly."
    these_settings = mdp_file_settings(
        num_steps=250000, fep_lambdas=lambda_step_object.linear_lambdas(3)
    )
    assert these_settings.num_steps == 250000
    assert these_settings.fep_lambdas.lambda_steps == [0, 0.5, 1]


def test_mdp_string_formatting():
    "Tests that mdp_file_settings successfully formats an mdp string."
    these_settings = mdp_file_settings(
        num_steps=250000, fep_lambdas=lambda_step_object.linear_lambdas(3)
    )
    base_string = """{mdp_settings.num_steps}
fep-lambdas    = {mdp_settings.fep_lambdas}"""

    correct_string = """250000
fep-lambdas    = 0.000 0.500 1.000"""
    assert these_settings.format_mdp(base_string) == correct_string
