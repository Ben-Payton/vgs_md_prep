from pathlib import Path
import subprocess
import os
from openbabel import pybel

# pull details from file name


def get_file_details(pdb_file_path: Path) -> dict:
    """Gets the pdb files resname, charge, and multiplicity

    Scrapes the files format for the residue name, charge, and spin multiplicity.
    The file must have the format: <3-letter-residue-name>_charge_multiplicity.pdb
    i.e. res_-1_2 has the residue name res and charge of -1 and a spin multiplicity of 2.

    Args:
        pdb_file_path (Path): The path to the input pdb file.

    Raises:
        TypeError: if the pdb file can not be parsed as a Path object
        ValueError: If the filepath does not have the pdb suffix
        ValueError: the file name is formatted incorrectly
        ValueError: the charge can not be parsed from the file name as an int
        ValueError: multiplicity can not be parsed from the file name as an int >= 1

    Returns:
        dict: a dictionary with the key value pairs: resName, charge, and mult
    """
    if type(pdb_file_path) is not Path:
        try:
            pdb_file_path = Path(pdb_file_path)
        except TypeError:
            raise TypeError(
                f"pdb_file_path ({pdb_file_path}) could not be parsed as file path."
            )
    if pdb_file_path.suffix != ".pdb":
        raise ValueError(f"pdb_file_path ({pdb_file_path}) does not have .pdb suffix")
    data = str(pdb_file_path.stem).split("_")
    if len(data) != 3:
        raise ValueError(
            f"pdb_file_path ({pdb_file_path}) does not follow file format <threeLetterCode>_<charge>_<multiplicity>.pdb"
        )

    if len(data[0]) != 3:
        raise ValueError(
            f"pdb_file_path ({pdb_file_path}) does not start with a 3 letter code."
        )
    try:
        data[1] = int(data[1])
    except ValueError:
        raise ValueError(
            f"could not parse charge from pdb_file_path ({pdb_file_path}). needs to fit format   <threeLetterCode>_<charge>_<multiplicity>.pdb"
        )
    try:
        data[2] = int(data[2])
    except ValueError:
        raise ValueError(
            f"could not parse multiplicity from pdb_file_path ({pdb_file_path}). needs to fit format   <threeLetterCode>_<charge>_<multiplicity>.pdb"
        )
    if data[2] < 1:
        raise ValueError(
            f"spin multiplicity of pdb_file_path ({pdb_file_path}) must be a value greater than 1."
        )
    return {"resName": data[0], "charge": int(data[1]), "mult": int(data[2])}


# prep open shell forcefield


def prep_open_shell_forcefield():
    """not yet implemented

    Raises:
        NotImplementedError: always
    """
    raise NotImplementedError
    pass


# prep standard forcefield


def prep_standard_forcefield(
    residue_pdb_path: Path, output_path: Path, charge_method: str = "bcc"
):
    """Prepares a standard forcefield using openbabel and antechamber.

    Args:
        residue_pdb_path (Path): the path to the pdb file.
        output_path (Path): the path to an output directory.
        charge_method (str, optional): The antechamber charge method used. Defaults to "bcc".

    Raises:
        NotImplementedError: Have not implemeneted resp method for charge_method

    Returns:
        Path: The Path to the mol2 file
    """

    residue_information = get_file_details(residue_pdb_path)
    mol2_path = output_path / f"{residue_information['resName']}.mol2"
    with open(residue_pdb_path, "r") as pdb_file:
        mol_creator = pybel.readstring("pdb", pdb_file.read())
    if not output_path.is_dir():
        output_path.mkdir(parents=True)
    mol_creator.write("mol2", str(mol2_path), overwrite=True)

    if charge_method != "resp":
        current_dir = Path(os.getcwd())
        os.chdir(mol2_path.parent)
        subprocess.run(
            [
                "antechamber",
                "-i",
                str(mol2_path),
                "-fi",
                "mol2",
                "-fo",
                "mol2",
                "-o",
                str(mol2_path),
                "-c",
                f"{charge_method}",
                "-nc",
                str(residue_information["charge"]),
            ]
        )
        os.chdir(current_dir)
        return mol2_path
    elif charge_method == "resp":
        raise NotImplementedError
        # use orca and antechamber
        pass
    pass


# check ff params available
def check_forcefield_parameters(mol2_file_path: Path):
    """check the mol2 file using parmchk

    Args:
        mol2_file_path (Path): The Path to the mol file.
    """

    current_dir = Path(os.getcwd())
    os.chdir(mol2_file_path.parent)
    subprocess.run(
        [
            "parmchk2",
            "-i",
            f"{mol2_file_path}",
            "-f",
            "mol2",
            "-o",
            f"{str(mol2_file_path)[:-5]}.frcmod",
        ]
    )
    os.chdir(current_dir)
    pass


# create leap input
#   This may need to go into a file, if that is the case then have it return path to file
def create_leap_input(resname: str, tleap_input_path: Path) -> Path:
    """_summary_

    Args:
        resname (str): The name of the residue
        tleap_input_path (Path): Path to the tleap input file

    Returns:
        Path: Path to the tleap input
    """

    final_string = f"""source leaprc.gaff
    mods = loadAmberParams {resname}.frcmod
    mol = loadMol2 {resname}.mol2
    saveAmberParm mol {resname}.prmtop {resname}.inpcrd
    quit"""
    tleap_input_path.write_text(final_string)
    return tleap_input_path


# create amber topology
#   if I can get this to read in a string then do. More versatile may just be to take in an input, use it, then delete it.
def create_amber_topology(
    tleap_input_path: Path, remove_input: bool = True
) -> tuple[Path, Path]:
    """Creates amber topology files using tleap.

    Args:
        tleap_input_path (Path): The path to the tleap input file.
        remove_input (bool, optional): Whether or not to delete the tleap input (good for debugging). Defaults to True.

    Returns:
        tuple[Path,Path]: The paths to the .prmtop and .inpcrd respectively
    """
    current_dir = Path(os.getcwd())
    os.chdir(tleap_input_path.parent)
    subprocess.run(["tleap", "-s", "-f", str(tleap_input_path)])
    os.chdir(current_dir)
    if remove_input:
        os.remove(tleap_input_path)
    return_path = str(tleap_input_path)[: -1 * len(str(tleap_input_path.suffix))]
    return Path(str(return_path) + ".prmtop"), Path(str(return_path) + ".inpcrd")


# convert amber to gromacs
#   Need acpype


def convert_amber_to_gromacs(
    prmtop_path: Path, inpcrd_path: Path, residue_name: str
) -> Path:
    """Creates a gromacs topology from amber topology files using acpype

    Args:
        prmtop_path (Path): The Path to the amber .prmtop file.
        inpcrd_path (Path): The Path to the amber .inpcrd file.
        residue_name (str): The 3 letter residue name.

    Returns:
        Path: The Path to the created .top file.
    """
    current_dir = Path(os.getcwd())
    os.chdir(prmtop_path.parent)
    subprocess.run(
        [
            "acpype",
            "-p",
            f"{prmtop_path}",
            "-x",
            f"{inpcrd_path}",
            "-b",
            f"{residue_name}",
        ]
    )
    os.chdir(current_dir)
    return prmtop_path / f"{residue_name}.amb2gmx" / f"{residue_name}_GMX.top"


def pdb_to_amb_to_gmx(pdb_file_path: Path, remove_tleap_input=True) -> Path:
    """Converts a pdb file to a gromacs topology

    Args:
        pdb_file_path (Path): Path to the pdb file for conversion.
        remove_tleap_input (bool, optional): Whether or not to delete the tleap input (good for debugging).. Defaults to True.

    Returns:
        Path: _description_
    """
    file_info = get_file_details(pdb_file_path)
    if file_info["mult"] > 1:
        prep_open_shell_forcefield()
    else:
        mol2_path = prep_standard_forcefield
    check_forcefield_parameters(mol2_file_path=mol2_path)
    tleap_input_path = f"{file_info['resName']}.inp"
    create_leap_input(file_info["resName"], tleap_input_path)
    prmtop_path, inpcrd_path = create_amber_topology(
        tleap_input_path, remove_tleap_input
    )
    path_to_gmx_top = convert_amber_to_gromacs(
        prmtop_path, inpcrd_path, file_info["resName"]
    )
    return path_to_gmx_top
