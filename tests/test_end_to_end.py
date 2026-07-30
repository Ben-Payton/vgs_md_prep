from src.vgs_md_prep.file_conversion import xyz_to_pdb, pdb_to_amb_to_gmx
from pathlib import Path


def test_xyz_to_pdb():
    "testing xyz to pdb"
    base_path = Path(__file__).parent
    pdb_paths = xyz_to_pdb.convert_xyzs_to_pdbs(
        base_path / "xyzs" / "testing" / "*.xyz", base_path / "pdbs" / "generated"
    )
    for pdb_file in pdb_paths:
        file_info = pdb_to_amb_to_gmx.get_file_details(pdb_file)
        mol2_path = pdb_to_amb_to_gmx.prep_standard_forcefield(
            pdb_file, base_path / "mols" / "generated"
        )
        pdb_to_amb_to_gmx.check_forcefield_parameters(mol2_path)
        tleap_input = pdb_to_amb_to_gmx.create_leap_input(
            file_info["resName"], mol2_path.parent / f"{file_info['resName']}.inp"
        )
        prmtop_path, inpcrd_path = pdb_to_amb_to_gmx.create_amber_topology(tleap_input)
        pdb_to_amb_to_gmx.convert_amber_to_gromacs(
            prmtop_path, inpcrd_path, str(prmtop_path.stem)
        )
