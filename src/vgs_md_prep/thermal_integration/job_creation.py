from ..mdp_generation.mdp_file_creation import mdp_file_settings
from ..mdp_generation.lambda_generation import lambda_step_object
from pathlib import Path
import os
from ..templates.thermal_integration_mdp import (
    step_1_min_mdp,
    step_2_nvt_mdp,
    step_3_npt,
    step_4_npt2,
    step_prod,
)


def create_mdps(
    num_coulombic_lambdas: int, target_molecule: str, target_path: Path
) -> list[Path]:
    """_summary_

    Args:
        num_coulombic_lambdas (int): The number of linear states for a number of coulombic lambda steps.
        target_molecule (str): The target molecule id for thermodynamic integration.
        target_path (Path): The path to create all of the mdp files.

    Returns:
        list[Path]: List of all of the paths where files are created
    """

    # Create default vanderwals steps
    vdw_lambdas = lambda_step_object.linear_lambdas(12)

    # create specified lambda steps for coulombic steps
    coulombic_lambdas = lambda_step_object.linear_lambdas(num_coulombic_lambdas)

    # balance coulomb and vdw such that coulomb fades in first
    coulombic_lambdas.balance(vdw_lambdas)

    # create fep lambdas and have them occure at the begining
    fep_lambdas = lambda_step_object.linear_lambdas(5)
    fep_lambdas.extend_right(len(coulombic_lambdas) - 5)

    num_lambda_states = len(coulombic_lambdas)

    step1_settings = mdp_file_settings(
        num_steps=25_000,
        fep_lambdas=fep_lambdas,
        vdw_lambdas=vdw_lambdas,
        coulomb_lambdas=coulombic_lambdas,
        target_molecule=target_molecule,
    )
    step2_settings = mdp_file_settings(
        num_steps=250_000,
        fep_lambdas=fep_lambdas,
        vdw_lambdas=vdw_lambdas,
        coulomb_lambdas=coulombic_lambdas,
        target_molecule=target_molecule,
    )

    for i in range(num_lambda_states):
        step1_settings.lambda_state = i + 1
        step2_settings.lambda_state = i + 1
        current_folder = target_path / f"{i + 1}/"
        os.makedirs(current_folder)
        step1_settings.write_mdp(step_1_min_mdp, current_folder / "step1.mdp")
        step2_settings.write_mdp(step_2_nvt_mdp, current_folder / "step2.mdp")
        step2_settings.write_mdp(step_3_npt, current_folder / "step3.mdp")
        step2_settings.write_mdp(step_4_npt2, current_folder / "step4.mdp")
        step2_settings.write_mdp(step_prod, current_folder / "step5.mdp")

    pass
