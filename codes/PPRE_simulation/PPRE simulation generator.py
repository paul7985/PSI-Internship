import at 
import matplotlib.pyplot as plt
import numpy as np
import os

ring = at.load_mat('C:\\Tragus\\toPaul\\SLS2_lattice.mat')


#Parameters
Nturns_before_detuning = 10000
N_turns_tracking = 20000
tunes = ring.get_tune()
tune_x = tunes[0]
range_of_study = 0.012
starting_tune, ending_tune = tune_x - range_of_study / 2, tune_x + range_of_study / 2
N_points_tune = 500
tune_range = np.linspace(starting_tune, ending_tune, N_points_tune)
frev = ring.get_revolution_frequency()
Nparts = 1000
kick_angle=1e-7

elemdata0, ringdata, elemdata = at.get_optics(ring, refpts=np.arange(len(ring)) + 1)
orbit = elemdata.closed_orbit
sigma_matrix = at.sigma_matrix(ring)
beam = at.beam(nparts=Nparts, sigma=sigma_matrix, orbit=orbit[0, :])

def calculate_rms(x):
    x_mean = np.mean(x, axis=0)
    return np.sqrt(np.mean(x_mean**2))

def calculate_emittance(kicked_beam):
    x = kicked_beam[0, :, :, :]  
    x_mean = np.mean(x)
    x = x - x_mean
    x_prime = kicked_beam[1, :, :, :]  
    x_prime_mean = np.mean(x_prime)
    x_prime = x_prime - x_prime_mean
    emittance = np.sqrt((np.mean(x**2) * np.mean(x_prime**2)) - (np.mean(x * x_prime))**2)
    return emittance

rms_values = []
beam_sizes = []
emittances = []

for i, tune in enumerate(tune_range):
    print(f'Simulations started ({i+1}/{len(tune_range)})')
    print(f'Tune value : {tune}')
    print()
    
    acmpole = at.VariableMultipole('ACMPOLE', AmplitudeB=kick_angle, FrequencyB=tune * frev) #multipole element with PPRE frequency
    fastringnorad, fastringrad = at.fast_ring(ring)
    fastringrad.insert(idx=4, elem=acmpole)
    
    begin_traj, _, _ = fastringrad.track(beam, nturns=Nturns_before_detuning, refpts=fastringrad[-1])
    transition_coordinates = begin_traj[:, :, -1, -1]
    print('Nominal values reached for this tune value')
    
    xout, _, _ = fastringrad.track(transition_coordinates, nturns=N_turns_tracking, refpts=np.arange(len(fastringrad)) + 1)
    print(f'Whole tracking done for tune = {tune}')
    print()
    
    x = xout[0, :, -1, :] 
    rms = calculate_rms(x)
    rms_values.append(rms)
    emittance = calculate_emittance(xout)
    emittances.append(emittance)
    elemdata0, ringdata, elemdata = at.linopt6(fastringrad, refpts=fastringrad[-1])
    betas = elemdata.beta
    betax = betas[0][0]
    beam_sizes.append(np.sqrt(emittance * betax))
    print(f'Calculations and appendings done ({i+1}/{len(tune_range)})')
    print()
    print()


output_directory = 'C:\\Tragus\\Codes\\10th week'


os.makedirs(output_directory, exist_ok=True)
output_file = os.path.join(output_directory, f'plot_data_angle{kick_angle}.txt')
with open(output_file, 'w') as f:  
    f.write('excitation_frequencies BeamSizes(µm) RMSValues(µm) Emittances\n')
    for i in range(len(excitation_frequencies)):
        f.write(f"{excitation_frequencies[i]} {beam_sizes[i]} {rms_values[i]} {emittances[i]}\n")
