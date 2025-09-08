import numpy as np
import matplotlib.pyplot as plt
import at


ring = at.load_mat('C:\\Tragus\\toPaul\\SLS2_lattice.mat')
frev = ring.get_revolution_frequency()


input_file = 'C:\\Tragus\\Codes\\10th week\\plot_data_vertical.txt'
data = np.loadtxt(input_file, skiprows=1)  

excitation_frequencies = data[:, 0]
beam_sizes = data[:, 1]
rms_values = data[:, 2]
emittances = data[:, 3]

tunes = ring.get_tune()
tune_y = tunes[1]
acmpole = at.VariableMultipole('ACMPOLE', AmplitudeA=5.0e-8, FrequencyA=tune_y * frev)
fastringnorad, fastringrad = at.fast_ring(ring)
fastringrad.insert(idx=4, elem=acmpole)
elemdata0, ringdata, elemdata = at.linopt6(fastringrad, refpts=fastringrad[-1])
betas = elemdata.beta
betay = betas[0][1]

tune_values = (excitation_frequencies * 1e3) / frev
filtered_indices = np.arange(0, len(excitation_frequencies), 80)
filtered_frequencies = excitation_frequencies[filtered_indices]
filtered_tunes = tune_values[filtered_indices]

#moving average function just to smoothen the plot
def moving_average(x, w):
    return np.convolve(x, np.ones(w), 'valid') / w


window_size = 12 
smoothed_rms_values = moving_average(rms_values, window_size)
smoothed_emittances = moving_average(emittances, window_size)


new_frequencies = excitation_frequencies[:len(smoothed_rms_values)]

fig, ax1 = plt.subplots()


ax1.plot(excitation_frequencies, beam_sizes, label='Beam Size', color='b')
ax1.plot(new_frequencies, smoothed_rms_values, label='RMS Oscillation', color='g')
ax1.set_xlabel('Excitation Frequency (kHz)')
ax1.set_ylabel(r'RMS Oscillation ($\mu$m)')
ax1.axvline(x=tune_x*frev*1e-3)
ax2 = ax1.twinx()
ax2.plot(new_frequencies, smoothed_emittances* 1e9, label='Emittance', color='r')
ax2.set_ylabel('Emittance (nm.rad)')

ax2 = ax1.twiny()
ax2.set_xlabel('Corresponding Tune Value')
ax2.set_xlim(ax1.get_xlim())
ax2.set_xticks(filtered_frequencies)
ax2.set_xticklabels([f'{tune:.4f}' for tune in filtered_tunes])
ax2.xaxis.set_tick_params(rotation=45)
fig.legend()


# fig, ax1 = plt.subplots()

# ax1.plot(excitation_frequencies, emittances*1e9, label='Emittance', color='r')
# ax1.set_xlabel('Excitation Frequency (kHz)')
# ax1.set_ylabel('Emittance (nm.rad)')
# ax1.legend(loc='upper left')

# ax2 = ax1.twiny()
# ax2.set_xlabel('Corresponding Tune Value')
# ax2.set_xlim(ax1.get_xlim())
# ax2.set_xticks(filtered_frequencies)
# ax2.set_xticklabels([f'{tune:.4f}' for tune in filtered_tunes])
# ax2.xaxis.set_tick_params(rotation=45)

plt.show()