from ..templates.thermal_integration_mdp import (
    step_1_min_mdp,
    step_2_nvt_mdp,
    step_3_npt,
    step_4_npt2,
    step_prod,
)
from .lambda_generation import lambda_step_object
from pathlib import Path
import os
class mdp_file_settings:
    def __init__(
        self,
        num_steps: float,
        fep_lambdas: lambda_step_object | None = None,
        vdw_lambdas: lambda_step_object | None = None,
        coulomb_lambdas: lambda_step_object | None = None,
        lambda_state: int = 1,
        target_molecule: str | None= None,
        step_size: float = 0.002,
    ):
        self.num_steps = num_steps
        self.fep_lambdas = fep_lambdas
        self.vdw_lambdas = vdw_lambdas
        self.coulomb_lambdas = coulomb_lambdas
        self.lambda_state = lambda_state
        self.target_molecule = target_molecule
        self.step_size = step_size

    def format_mdp(self, template_string: str):
        return template_string.format(mdp_settings=self)

    def write_mdp(self, template_string: str, output_location: Path):
        os.makedirs(output_location.parent)
        with open(output_location, "w") as mdp_file:
            mdp_file.write(self.format_mdp(template_string))
        return output_location
