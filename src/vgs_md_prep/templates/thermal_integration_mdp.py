step_1_min_mdp = """; VARIOUS PREPROCESSING OPTIONS
; this file in its entirety was taken from https://github.com/MobleyLab/FreeSolv/tree/master/gromacs_mdpfiles/DG_mdp
; this will be the first step at each lambda value (minimize.X.mdp)

; RUN CONTROL PARAMETERS
integrator               = steep
; Start time and timestep in ps
tinit                    = 0
dt                       = {mdp_settings.step_size}
nsteps                   = {mdp_settings.num_steps} 
; mode for center of mass motion removal
comm-mode                = Linear
; number of steps for center of mass motion removal
nstcomm                  = 1

; ENERGY MINIMIZATION OPTIONS
; Force tolerance and initial step-size
emtol                    = 100
emstep                   = 0.01
; Max number of iterations in relax_shells
niter                    = 20
; Step size (1/ps^2) for minimization of flexible constraints
fcstep                   = 0
; Frequency of steepest descents steps when doing CG
nstcgsteep               = 1000
nbfgscorr                = 10

; OUTPUT CONTROL OPTIONS
; Output frequency for coords (x), velocities (v) and forces (f)
nstxout                  = 0
nstvout                  = 0
nstfout                  = 0
; Output frequency for energies to log file and energy file
nstlog                   = 100
nstenergy                = 100
; Output frequency and precision for xtc file
nstxtcout                = 0
xtc-precision            = 1000

; NEIGHBORSEARCHING PARAMETERS
; nblist update frequency
nstlist                  = 10
; Periodic boundary conditions: xyz (default), no (vacuum)
; or full (infinite systems only)
pbc                      = xyz
; nblist cut-off        
rlist                    = 1.2

; OPTIONS FOR ELECTROSTATICS AND VDW
; Method for doing electrostatics
coulombtype              = pme
rcoulomb-switch          = 0
rcoulomb                 = 1.0
; Method for doing Van der Waals
vdw-type                 = Switch
; cut-off lengths       
rvdw-switch              = 0.9
rvdw                     = 1.0
; Apply long range dispersion corrections for Energy and Pressure
DispCorr                 = AllEnerPres
; Spacing for the PME/PPPM FFT grid
fourierspacing           = 0.10
; FFT grid size, when a value is 0 fourierspacing will be used
fourier_nx               = 0
fourier_ny               = 0
fourier_nz               = 0
; EWALD/PME/PPPM parameters
pme_order                = 6
ewald_rtol               = 1e-06
ewald_geometry           = 3d
epsilon_surface          = 0

; OPTIONS FOR WEAK COUPLING ALGORITHMS
; Temperature coupling  
Tcoupl                   = no
; Groups to couple separately
tc-grps                  = System
; Time constant (ps) and reference temperature (K)
tau_t                    = 2.0
ref_t                    = 298.15
; Pressure coupling     
Pcoupl                   = no
Pcoupltype               = isotropic
; Time constant (ps), compressibility (1/bar) and reference P (bar)
tau_p                    = 1
compressibility          = 4.5e-5
ref_p                    = 1.01325

; GENERATE VELOCITIES FOR STARTUP RUN
gen_vel                  = yes
gen_temp                 = 298
gen_seed                 = 1993

; OPTIONS FOR BONDS    
constraints              = hbonds
; Type of constraint algorithm
constraint-algorithm     = Lincs
; Do not constrain the start configuration
unconstrained-start      = no
; Use successive overrelaxation to reduce the number of shake iterations
Shake-SOR                = no
; Relative tolerance of shake
shake-tol                = 1e-04
; Highest order in the expansion of the constraint coupling matrix
lincs-order              = 12
; Number of iterations in the final step of LINCS. 1 is fine for
; normal simulations, but use 2 to conserve energy in NVE runs.
; For energy minimization with constraints it should be 4 to 8.
; Lincs will write a warning to the stderr if in one step a bond
; rotates over more degrees than
lincs-warnangle          = 30
; Convert harmonic bonds to morse potentials
morse                    = no

; FREE ENERGY CONTROL
free-energy              = yes
init_lambda_state        = {mdp_settings.lambda_state}
fep_lambdas              = {mdp_settings.fep_lambdas}
vdw_lambdas              = {mdp_settings.vdw_lambdas}
coul-lambdas             = {mdp_settings.coulomb_lambdas}
couple-moltype           = {mdp_settings.target_molecule}
couple-lambda0           = vdw-q
couple-lambda1           = none
couple-intramol          = no
sc-alpha                 = 0.5
sc-sigma                 = 0.3
sc-power                 = 1
sc-coul                  = no
nstdhdl                  = 100
calc-lambda-neighbors    = -1"""

step_2_nvt_mdp = """; VARIOUS PREPROCESSING OPTIONS
; this file in its entirety was taken from https://github.com/MobleyLab/FreeSolv/tree/master/gromacs_mdpfiles/DG_mdp
; this will be the second step at each lambda value (equil_nvt.X.mdp)

; RUN CONTROL PARAMETERS
integrator               = sd
; Start time and timestep in ps
tinit                    = 0
dt                       = {mdp_settings.step_size}
nsteps                   = {mdp_settings.num_steps} 
; mode for center of mass motion removal
comm-mode                = Linear
; number of steps for center of mass motion removal
nstcomm                  = 1

; ENERGY MINIMIZATION OPTIONS
; Force tolerance and initial step-size
emtol                    = 100
emstep                   = 0.01
; Max number of iterations in relax_shells
niter                    = 20
; Step size (1/ps^2) for minimization of flexible constraints
fcstep                   = 0
; Frequency of steepest descents steps when doing CG
nstcgsteep               = 1000
nbfgscorr                = 10

; OUTPUT CONTROL OPTIONS
; Output frequency for coords (x), velocities (v) and forces (f)
nstxout                  = 5000
nstvout                  = 5000
nstfout                  = 5000
; Output frequency for energies to log file and energy file
nstlog                   = 100
nstenergy                = 100
; Output frequency and precision for xtc file
nstxtcout                = 0
xtc-precision            = 1000

; NEIGHBORSEARCHING PARAMETERS
; nblist update frequency
nstlist                  = 10
; Periodic boundary conditions: xyz (default), no (vacuum)
; or full (infinite systems only)
pbc                      = xyz
; nblist cut-off        
rlist                    = 1.2

; OPTIONS FOR ELECTROSTATICS AND VDW
; Method for doing electrostatics
coulombtype              = pme
rcoulomb-switch          = 0
rcoulomb                 = 1.0
; Method for doing Van der Waals
vdw-type                 = Switch
; cut-off lengths       
rvdw-switch              = 0.9
rvdw                     = 1.0
; Apply long range dispersion corrections for Energy and Pressure
DispCorr                 = AllEnerPres
; Extension of the potential lookup tables beyond the cut-off
; Spacing for the PME/PPPM FFT grid
fourierspacing           = 0.10
; FFT grid size, when a value is 0 fourierspacing will be used
fourier_nx               = 0
fourier_ny               = 0
fourier_nz               = 0
; EWALD/PME/PPPM parameters
pme_order                = 6
ewald_rtol               = 1e-06
ewald_geometry           = 3d
epsilon_surface          = 0

; OPTIONS FOR WEAK COUPLING ALGORITHMS
; Temperature coupling  
Tcoupl                   = no
; Groups to couple separately
tc-grps                  = System
; Time constant (ps) and reference temperature (K)
tau_t                    = 2.0
ref_t                    = 298.15
; Pressure coupling     
Pcoupl                   = no
Pcoupltype               = isotropic
; Time constant (ps), compressibility (1/bar) and reference P (bar)
tau_p                    = 1
compressibility          = 4.5e-5
ref_p                    = 1.01325

; GENERATE VELOCITIES FOR STARTUP RUN
gen_vel                  = yes
gen_temp                 = 298.15
gen_seed                 = 1993
continuation             = no

; OPTIONS FOR BONDS    
constraints              = hbonds
; Type of constraint algorithm
constraint-algorithm     = Lincs
; Use successive overrelaxation to reduce the number of shake iterations
Shake-SOR                = no
; Relative tolerance of shake
shake-tol                = 1e-04
; Highest order in the expansion of the constraint coupling matrix
lincs-order              = 12
; Number of iterations in the final step of LINCS. 1 is fine for
; normal simulations, but use 2 to conserve energy in NVE runs.
; For energy minimization with constraints it should be 4 to 8.
; Lincs will write a warning to the stderr if in one step a bond
; rotates over more degrees than
lincs-warnangle          = 30
; Convert harmonic bonds to morse potentials
morse                    = no

; FREE ENERGY CONTROL
free-energy              = yes
init_lambda_state        = {mdp_settings.lambda_state}
fep_lambdas              = {mdp_settings.fep_lambdas}
vdw_lambdas              = {mdp_settings.vdw_lambdas}
coul-lambdas             = {mdp_settings.coulomb_lambdas}
couple-moltype           = {mdp_settings.target_molecule}
couple-lambda0           = vdw-q
couple-lambda1           = none
couple-intramol          = no
sc-alpha                 = 0.5
sc-sigma                 = 0.3
sc-power                 = 1
sc-coul                  = no
nstdhdl                  = 100
calc-lambda-neighbors    = -1 """

step_3_npt = """; VARIOUS PREPROCESSING OPTIONS
; this file in its entirety was taken from https://github.com/MobleyLab/FreeSolv/tree/master/gromacs_mdpfiles/DG_mdp
; this will be the third step at each lambda value (equil_npt.X.mdp)

; RUN CONTROL PARAMETERS
integrator               = sd
; Start time and timestep in ps
tinit                    = 0
dt                       = {mdp_settings.step_size}
nsteps                   = {mdp_settings.num_steps} 
; mode for center of mass motion removal
comm-mode                = Linear
; number of steps for center of mass motion removal
nstcomm                  = 1

; ENERGY MINIMIZATION OPTIONS
; Force tolerance and initial step-size
emtol                    = 100
emstep                   = 0.01
; Max number of iterations in relax_shells
niter                    = 20
; Step size (1/ps^2) for minimization of flexible constraints
fcstep                   = 0
; Frequency of steepest descents steps when doing CG
nstcgsteep               = 1000
nbfgscorr                = 10

; OUTPUT CONTROL OPTIONS
; Output frequency for coords (x), velocities (v) and forces (f)
nstxout                  = 5000
nstvout                  = 5000
nstfout                  = 5000
; Output frequency for energies to log file and energy file
nstlog                   = 100
nstenergy                = 100
; Output frequency and precision for xtc file
nstxtcout                = 0
xtc-precision            = 1000

; NEIGHBORSEARCHING PARAMETERS
; nblist update frequency
nstlist                  = 10
; Periodic boundary conditions: xyz (default), no (vacuum)
; or full (infinite systems only)
pbc                      = xyz
; nblist cut-off        
rlist                    = 1.2

; OPTIONS FOR ELECTROSTATICS AND VDW
; Method for doing electrostatics
coulombtype              = pme
rcoulomb-switch          = 0
rcoulomb                 = 1.0
; Method for doing Van der Waals
vdw-type                 = Switch
; cut-off lengths       
rvdw-switch              = 0.9
rvdw                     = 1.0
; Apply long range dispersion corrections for Energy and Pressure
DispCorr                 = AllEnerPres
; Extension of the potential lookup tables beyond the cut-off
; Spacing for the PME/PPPM FFT grid
fourierspacing           = 0.10
; FFT grid size, when a value is 0 fourierspacing will be used
fourier_nx               = 0
fourier_ny               = 0
fourier_nz               = 0
; EWALD/PME/PPPM parameters
pme_order                = 6
ewald_rtol               = 1e-06
ewald_geometry           = 3d
epsilon_surface          = 0

; OPTIONS FOR WEAK COUPLING ALGORITHMS
; Temperature coupling  
Tcoupl                   = berendsen
; Groups to couple separately
tc-grps                  = System
; Time constant (ps) and reference temperature (K)
tau_t                    = 0.1
ref_t                    = 298.15
; Pressure coupling     
Pcoupl                   = berendsen
Pcoupltype               = isotropic
; Time constant (ps), compressibility (1/bar) and reference P (bar)
tau_p                    = 1
compressibility          = 4.5e-5
ref_p                    = 1.01325

; GENERATE VELOCITIES FOR STARTUP RUN
gen_vel                  = no
continuation             = yes

; OPTIONS FOR BONDS    
constraints              = hbonds
; Type of constraint algorithm
constraint-algorithm     = Lincs
; Use successive overrelaxation to reduce the number of shake iterations
Shake-SOR                = no
; Relative tolerance of shake
shake-tol                = 1e-04
; Highest order in the expansion of the constraint coupling matrix
lincs-order              = 12
; Number of iterations in the final step of LINCS. 1 is fine for
; normal simulations, but use 2 to conserve energy in NVE runs.
; For energy minimization with constraints it should be 4 to 8.
; Lincs will write a warning to the stderr if in one step a bond
; rotates over more degrees than
lincs-warnangle          = 30
; Convert harmonic bonds to morse potentials
morse                    = no

; FREE ENERGY CONTROL                                                                  
free-energy              = yes                                                                  
init_lambda_state        = {mdp_settings.lambda_state}                                                              
fep_lambdas              = {mdp_settings.fep_lambdas}
vdw_lambdas              = {mdp_settings.vdw_lambdas}
coul-lambdas             = {mdp_settings.coulomb_lambdas}
couple-moltype           = {mdp_settings.target_molecule}
couple-lambda0           = vdw-q                                                                
couple-lambda1           = none                                                                 
couple-intramol          = no                                                                   
sc-alpha                 = 0.5                                                                  
sc-sigma                 = 0.3                                                                  
sc-power                 = 1                                                                
sc-coul                  = no                                                                   
nstdhdl                  = 100                                                                  
calc-lambda-neighbors    = -1    """

step_4_npt2 = """; VARIOUS PREPROCESSING OPTIONS
; this file in its entirety was taken from https://github.com/MobleyLab/FreeSolv/tree/master/gromacs_mdpfiles/DG_mdp
; this will be the fourth step at each lambda value (equil_npt2.X.mdp)


; RUN CONTROL PARAMETERS
integrator               = sd
; Start time and timestep in ps
tinit                    = 0
dt                       = {mdp_settings.step_size}
nsteps                   = {mdp_settings.num_steps} 
; mode for center of mass motion removal
comm-mode                = Linear
; number of steps for center of mass motion removal
nstcomm                  = 1

; ENERGY MINIMIZATION OPTIONS
; Force tolerance and initial step-size
emtol                    = 100
emstep                   = 0.01
; Max number of iterations in relax_shells
niter                    = 20
; Step size (1/ps^2) for minimization of flexible constraints
fcstep                   = 0
; Frequency of steepest descents steps when doing CG
nstcgsteep               = 1000
nbfgscorr                = 10

; OUTPUT CONTROL OPTIONS
; Output frequency for coords (x), velocities (v) and forces (f)
nstxout                  = 5000
nstvout                  = 5000
nstfout                  = 5000
; Output frequency for energies to log file and energy file
nstlog                   = 100
nstenergy                = 100
; Output frequency and precision for xtc file
nstxtcout                = 0
xtc-precision            = 1000

; NEIGHBORSEARCHING PARAMETERS
; nblist update frequency
nstlist                  = 10
; Periodic boundary conditions: xyz (default), no (vacuum)
; or full (infinite systems only)
pbc                      = xyz
; nblist cut-off        
rlist                    = 1.2

; OPTIONS FOR ELECTROSTATICS AND VDW
; Method for doing electrostatics
coulombtype              = pme
rcoulomb-switch          = 0
rcoulomb                 = 1.0
; Method for doing Van der Waals
vdw-type                 = Switch
; cut-off lengths       
rvdw-switch              = 0.9
rvdw                     = 1.0
; Apply long range dispersion corrections for Energy and Pressure
DispCorr                 = AllEnerPres
; Extension of the potential lookup tables beyond the cut-off
; Spacing for the PME/PPPM FFT grid
fourierspacing           = 0.10
; FFT grid size, when a value is 0 fourierspacing will be used
fourier_nx               = 0
fourier_ny               = 0
fourier_nz               = 0
; EWALD/PME/PPPM parameters
pme_order                = 6
ewald_rtol               = 1e-06
ewald_geometry           = 3d
epsilon_surface          = 0

; OPTIONS FOR WEAK COUPLING ALGORITHMS
; Temperature coupling  
Tcoupl                   = v-rescale
; Groups to couple separately
tc-grps                  = System
; Time constant (ps) and reference temperature (K)
tau_t                    = 0.0001
ref_t                    = 298.15 
; Pressure coupling     
Pcoupl                   = Parrinello-Rahman
Pcoupltype               = isotropic
; Time constant (ps), compressibility (1/bar) and reference P (bar)
tau_p                    = 10
compressibility          = 4.5e-5
ref_p                    = 1.01325

; GENERATE VELOCITIES FOR STARTUP RUN
gen_vel                  = no
continuation             = yes

; OPTIONS FOR BONDS    
constraints              = hbonds
; Type of constraint algorithm
constraint-algorithm     = Lincs
; Use successive overrelaxation to reduce the number of shake iterations
Shake-SOR                = no
; Relative tolerance of shake
shake-tol                = 1e-04
; Highest order in the expansion of the constraint coupling matrix
lincs-order              = 12
; Number of iterations in the final step of LINCS. 1 is fine for
; normal simulations, but use 2 to conserve energy in NVE runs.
; For energy minimization with constraints it should be 4 to 8.
; Lincs will write a warning to the stderr if in one step a bond
; rotates over more degrees than
lincs-warnangle          = 30
; Convert harmonic bonds to morse potentials
morse                    = no

; FREE ENERGY CONTROL                                                                      
free-energy              = yes                                                                  
init_lambda_state        = {mdp_settings.lambda_state}                                                               
fep_lambdas              = {mdp_settings.fep_lambdas}
vdw_lambdas              = {mdp_settings.vdw_lambdas}
coul-lambdas             = {mdp_settings.coulomb_lambdas}
couple-moltype           = {mdp_settings.target_molecule}
couple-lambda0           = vdw-q                                                                
couple-lambda1           = none                                                                 
couple-intramol          = no                                                                   
sc-alpha                 = 0.5                                                                  
sc-sigma                 = 0.3                                                                  
sc-power                 = 1                                                                  
sc-coul                  = no
nstdhdl                  = 100 
calc-lambda-neighbors    = -1      """


step_prod = """; VARIOUS PREPROCESSING OPTIONS
; this file in its entirety was taken from https://github.com/MobleyLab/FreeSolv/tree/master/gromacs_mdpfiles/DG_mdp
; this will be the fifth step at each lambda value (prod.X.mdp)

; RUN CONTROL PARAMETERS
integrator               = sd
; Start time and timestep in ps
tinit                    = 0
dt                       = {mdp_settings.step_size}
nsteps                   = {mdp_settings.num_steps}
; mode for center of mass motion removal
comm-mode                = Linear
; number of steps for center of mass motion removal
nstcomm                  = 1

; ENERGY MINIMIZATION OPTIONS
; Force tolerance and initial step-size
emtol                    = 100
emstep                   = 0.01
; Max number of iterations in relax_shells
niter                    = 20
; Step size (1/ps^2) for minimization of flexible constraints
fcstep                   = 0
; Frequency of steepest descents steps when doing CG
nstcgsteep               = 1000
nbfgscorr                = 10

; OUTPUT CONTROL OPTIONS
; Output frequency for coords (x), velocities (v) and forces (f)
nstxout                  = 0
nstvout                  = 0
nstfout                  = 0
; Output frequency for energies to log file and energy file
nstlog                   = 100
nstenergy                = 100
; Output frequency and precision for xtc file
nstxtcout                = 1000
xtc-precision            = 1000

; NEIGHBORSEARCHING PARAMETERS
; nblist update frequency
nstlist                  = 10 ;match Karisa
; Periodic boundary conditions: xyz (default), no (vacuum)
; or full (infinite systems only)
pbc                      = xyz
; nblist cut-off        
rlist                    = 1.2

; OPTIONS FOR ELECTROSTATICS AND VDW
; Method for doing electrostatics
coulombtype              = pme
rcoulomb-switch          = 0
rcoulomb                 = 1.0
; Method for doing Van der Waals
vdw-type                 = Switch
; cut-off lengths       
rvdw-switch              = 0.9
rvdw                     = 1.0
DispCorr                 = AllEnerPres
; Spacing for the PME/PPPM FFT grid
fourierspacing           = 0.10 ; Match Karisa
; FFT grid size, when a value is 0 fourierspacing will be used
fourier_nx               = 0
fourier_ny               = 0
fourier_nz               = 0
; EWALD/PME/PPPM parameters
pme_order                = 6 
ewald_rtol               = 1e-06 ; Match Karisa
ewald_geometry           = 3d
epsilon_surface          = 0

; OPTIONS FOR WEAK COUPLING ALGORITHMS
; Temperature coupling  
Tcoupl                   = v-rescale
; Groups to couple separately
tc-grps                  = System
; Time constant (ps) and reference temperature (K)
tau_t                    = 0.0001
ref_t                    = 298.15 
; Pressure coupling     
Pcoupl                   = Parrinello-Rahman
Pcoupltype               = isotropic
; Time constant (ps), compressibility (1/bar) and reference P (bar)
tau_p                    = 10
compressibility          = 4.5e-5
ref_p                    = 1.01325

; GENERATE VELOCITIES FOR STARTUP RUN
gen_vel                  = no
ld_seed = -1

; OPTIONS FOR BONDS    
constraints              = hbonds
; Type of constraint algorithm
constraint-algorithm     = Lincs
; Do not constrain the start configuration
continuation             = no

; Use successive overrelaxation to reduce the number of shake iterations
Shake-SOR                = no
; Relative tolerance of shake
shake-tol                = 1e-04
; Highest order in the expansion of the constraint coupling matrix
lincs-order              = 12 ; Match Karisa
; Lincs will write a warning to the stderr if in one step a bond
; rotates over more degrees than
lincs-warnangle          = 30
; Convert harmonic bonds to morse potentials
morse                    = no

; FREE ENERGY CONTROL                                                                              
free-energy              = yes                                                                  
init_lambda_state        = {mdp_settings.lambda_state}                                                                  
fep_lambdas              = {mdp_settings.fep_lambdas}
vdw_lambdas              = {mdp_settings.vdw_lambdas}
coul-lambdas             = {mdp_settings.coulomb_lambdas}
couple-moltype           = {mdp_settings.target_molecule} 
couple-lambda0           = vdw-q                                                                
couple-lambda1           = none                                                                 
couple-intramol          = no                                                                   
sc-alpha                 = 0.5                                                                  
sc-sigma                 = 0.3                                                                  
sc-power                 = 1                                                                 
sc-coul                  = no                                                                   
nstdhdl                  = 100                                                                  
calc-lambda-neighbors    = -1      """
