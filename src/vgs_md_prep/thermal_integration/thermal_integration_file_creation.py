from ..templates.thermal_integration_mdp import (
    step_1_min_mdp,
    step_2_nvt_mdp,
    step_3_npt,
    step_4_npt2,
    step_prod,
)
from .lambda_generation import lambdas_to_string


def format_thermal_integration_mdps(
    template_string: str,
    fep_lambdas: list[float],
    coulomb_lambdas: list[float],
    vdw_lambdas: list[float],
    target_molecule: str,
    lambda_state: int,
    num_steps: int = 250_000,
    step_size: float = 0.002,
) -> str:
    """formats a base mdp file string.

    Args:
        template_string (str): The thermal integration mdp string to format.
        fep_lambdas (list[float]): the lambda steps for fep.
        coulomb_lambdas (list[float]): The lambda steps for coulomb interactions.
        vdw_lambdas (list[float]): The lambda steps for vdw interactions.
        target_molecule (str): The name of the target molecule (3 letter code).
        num_steps (int, optional): The number of time steps to run. Defaults to 250_000.
        step_size (float, optional): The size of a time step (pico seconds). Defaults to 0.002.

    Returns:
        str: The formatted string
    """
    fep_lambdas = lambdas_to_string(fep_lambdas)
    coulomb_lambdas = lambdas_to_string(coulomb_lambdas)
    vdw_lambdas = lambdas_to_string(vdw_lambdas)

    return template_string.format(
        step_size=step_size,
        num_steps=num_steps,
        lambda_state=lambda_state,
        fep_lambdas=fep_lambdas,
        vdw_lambdas=vdw_lambdas,
        coulomb_lambdas=coulomb_lambdas,
        target_molecule=target_molecule,
    )
