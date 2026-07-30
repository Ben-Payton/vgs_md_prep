from openbabel import pybel
from pathlib import Path
from glob import glob


def convert_xyz_to_pdb(xyz_file_path: Path, output_dir: Path) -> Path:
    """Converts a molecule file from the xyz format to the pdb format.

    Args:
        xyz_file_path (Path): Path to a xyz file for an individual file.
        output_dir (Path): Path to directory where pdb file will be created.

    Raises:
        TypeError: xyz_file_path cannot be parsed as a file Path.
        TypeError: output_dir cannot be parsed as a file Path.
        FileNotFoundError: xyz_file_path could not be found.
        ValueError: output_dir is a file, not a folder.

    Returns:
        Path: Path to the created pdb file.
    """
    if type(xyz_file_path) is not Path:
        try:
            xyz_file_path = Path(xyz_file_path)
        except TypeError:
            raise TypeError(
                f"xyz_file_path ({xyz_file_path}) could not be parsed as file path."
            )

    if type(output_dir) is not Path:
        try:
            output_dir = Path(output_dir)
        except TypeError:
            raise TypeError(
                f"output_dir ({output_dir}) could not be parsed as file path."
            )

    if not xyz_file_path.is_file():
        raise FileNotFoundError(f"file {xyz_file_path} not found.")
    if output_dir.suffix != "":
        raise ValueError(f"output_dir {output_dir} appears to be a file, not a folder.")
    if not output_dir.is_dir():
        output_dir.mkdir(parents=True)

    with open(xyz_file_path, "r") as file:
        file_contents = file.read()
    mymol = pybel.readstring("xyz", file_contents)
    mymol.write("pdb", f"{output_dir / xyz_file_path.stem}.pdb", overwrite=True)

    return output_dir / (str(xyz_file_path.stem) + ".pdb")


def convert_xyzs_to_pdbs(
    xyz_file_path_patterns: Path, output_dir: Path = Path("./pdb")
) -> list[Path]:
    """Converts a set of files file from the xyz format to the pdb format.
    parameters.

    Args:
        xyz_file_path_patterns (Path): Path to a xyz file for an individual file.
        output_dir (Path, optional): Path to directory where pdb file will be created. Defaults to Path("./pdb").

    Returns:
        list[Path]: list of paths to the created pdb files.
    """
    output_files = []
    for xyz_file in glob(str(xyz_file_path_patterns)):
        output_files.append(convert_xyz_to_pdb(xyz_file, output_dir))
    return output_files
