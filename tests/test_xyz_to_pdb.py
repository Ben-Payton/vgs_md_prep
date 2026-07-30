from src.vgs_md_prep.file_conversion import xyz_to_pdb
from pathlib import Path
import os


def test_conversions():
    "test conversion from xyz to pdb"
    met_pdb = xyz_to_pdb.convert_xyz_to_pdb(
        Path(__file__).parent / "xyzs" / "testing" / "met_0_1.xyz",
        Path(__file__).parent / "pdbs" / "generated",
    )
    wat_pdb = xyz_to_pdb.convert_xyz_to_pdb(
        Path(__file__).parent / "xyzs" / "testing" / "wat_0_1.xyz",
        Path(__file__).parent / "pdbs" / "generated",
    )
    prp_pdb = xyz_to_pdb.convert_xyz_to_pdb(
        Path(__file__).parent / "xyzs" / "testing" / "prp_0_1.xyz",
        Path(__file__).parent / "pdbs" / "generated",
    )
    assert os.path.exists(met_pdb)
    assert os.path.exists(wat_pdb)
    assert os.path.exists(prp_pdb)
    os.remove(met_pdb)
    os.remove(wat_pdb)
    os.remove(prp_pdb)
    os.rmdir(met_pdb.parent)


def test_multi_conversion():
    "test converting multiple xyzs to pdbs"
    pdb_file_paths = xyz_to_pdb.convert_xyzs_to_pdbs(
        Path(__file__).parent / "xyzs" / "testing" / "*.xyz",
        Path(__file__).parent / "pdbs" / "generated",
    )
    for pdb_file in pdb_file_paths:
        assert os.path.exists(pdb_file)
        os.remove(pdb_file)
    os.rmdir(pdb_file_paths[0].parent)
