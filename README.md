# How to use

## Using Conda (Recommended for typical users)

HPC admin do not allow you to install needed dependancies without a conda environent. Fortunately, dependencies are easily installed.

```bash
conda create -n <your_env_name> -c conda-forge obabel ambertools acpype packmol
```

Once the conda environment is created, activate it.
```bash
conda activate <your_env_name>
```

Then install the package using pip
```bash
pip install git+ssh://git@github.com:vyas-research-group/vgs_md_prep.git
```

## Without Conda 

openbabel, ambertools, acpype, and packmol are all dependancies for vgs_md_prep, and you will need to install them locally so that the command line interfaces are available to the vgs_md_prep package. documentation on how to do so can be found at the following links.

If you are on windows it is **HIGHLY** recommended that you do so using windows subsystem for linux (WSL). Follow the instructions for your system at each software's website.

- [openbabel](https://openbabel.org/docs/Installation/install.html)
- [ambertools](https://ambermd.org/Installation.php)
- [acpype](https://github.com/alanwilter/acpype)
- [packmol](https://m3g.github.io/packmol/download.shtml) (recommended installing through pypi)