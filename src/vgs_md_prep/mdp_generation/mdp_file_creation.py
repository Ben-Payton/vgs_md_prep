from .lambda_generation import lambda_step_object
from pathlib import Path
import os


class mdp_file_settings:
    """A class to define and settings for gromacs mdp files and format template strings.

    formattable strings have places to input parameters in curly braces with
    `mdp_settings` as the object passed in.

    Example:

    \"""
    dt       = {mdp_settings.step_size}
    nsteps   = {mdp_settings.num_steps}
    """

    def __init__(
        self,
        num_steps: float,
        fep_lambdas: lambda_step_object | None = None,
        vdw_lambdas: lambda_step_object | None = None,
        coulomb_lambdas: lambda_step_object | None = None,
        lambda_state: int = 1,
        target_molecule: str | None = None,
        step_size: float = 0.002,
    ):
        """instantiates an mdp_file_settings object.

        Args:
            num_steps (float): The number of steps for a simulation to take
            fep_lambdas (lambda_step_object | None, optional): The fep lambda steps for a TI run. Defaults to None.
            vdw_lambdas (lambda_step_object | None, optional): The vdw lambda steps for a TI run. Defaults to None.
            coulomb_lambdas (lambda_step_object | None, optional): The coulimbic lambda steps for a TI run.. Defaults to None.
            lambda_state (int, optional): The lambda state for this TI run. Defaults to 1.
            target_molecule (str | None, optional): The target molecule to phase out in a TI run. Defaults to None.
            step_size (float, optional): The size of a time step in the simulation. Defaults to 0.002.
        """
        self.num_steps = num_steps
        self.fep_lambdas = fep_lambdas
        self.vdw_lambdas = vdw_lambdas
        self.coulomb_lambdas = coulomb_lambdas
        self.lambda_state = lambda_state
        self.target_molecule = target_molecule
        self.step_size = step_size

    def format_mdp(self, template_string: str) -> str:
        """Formats an mdp file template passed in the format of a string.

        the string must have mdp_settings as the object to format into.

        i.e. "{mdp_settings.num_steps}"

        Args:
            template_string (str): The template string to be formatted.

        Returns:
            str: The formatted string.
        """

        return template_string.format(mdp_settings=self)

    def write_mdp(self, template_string: str, output_location: Path) -> Path:
        """Writes an mdp file from a templated string.

        The string must have mdp_settings as the object to format into.

        i.e. "{mdp_settings.num_steps}"

        Args:
            template_string (str): The template string to be formatted.
            output_location (Path): The Path where the file will be created.

        Returns:
            Path: The Path where the file was created
        """
        os.makedirs(output_location.parent)
        with open(output_location, "w") as mdp_file:
            mdp_file.write(self.format_mdp(template_string))
        return output_location
