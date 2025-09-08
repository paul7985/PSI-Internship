import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import os

folder_path = r'C:\Tragus\Codes\10th week\Spectra data'

def get_flux(file_name):
    full_path = os.path.join(folder_path, file_name)
    data = pd.read_csv(full_path, delim_whitespace=True, header=None, skiprows=2).values

    # Extract x and y values
    xvals = np.unique(data[:, 0])
    yvals = np.unique(data[:, 1])
    
    #x and y intervals
    dthetax = xvals[1] - xvals[0]
    dthetay = yvals[1] - yvals[0]

    Fx = np.zeros(len(xvals))
    Fy = np.zeros(len(yvals))

    for i, x in enumerate(xvals):
        Fx[i] = np.sum(data[data[:, 0] == x, 2]) * dthetay * dthetax

    for i, y in enumerate(yvals):
        Fy[i] = np.sum(data[data[:, 1] == y, 2]) * dthetay * dthetax

    return xvals, Fx, yvals, Fy, data

xvals1, Fx1, yvals1, Fy1, data1 = get_flux('U70 test -1_0.txt')
xvals2, Fx2, yvals2, Fy2, data2 = get_flux('U70 test -1_1.txt')
xvals3, Fx3, yvals3, Fy3, data3 = get_flux('U70 test -1_2.txt')

mask = (xvals1 >= -0.2) & (xvals1 <= 0) #I added a mask to check for better purity values
xvals1_filtered = xvals1[mask]
Fx1_filtered = Fx1[mask]
Fx2_filtered = Fx2[mask]
Fx3_filtered = Fx3[mask]

# Figure 1: Flux as a function of $\\theta_x$
plt.figure(figsize=(10, 7))
plt.plot(xvals1, Fx1, linewidth = 3, label=r'$\phi, ε_x = 0.160 nm.rad$', color = 'limegreen')
plt.plot(xvals2, Fx2, linewidth = 3, label=r'$\phi, ε_x = 8.0 nm.rad$', color = 'salmon')
plt.plot(xvals3, Fx3, linewidth = 3, label=r'$\phi, ε_x = 16.0 nm.rad$', color = 'lightskyblue')
plt.xlabel(r'$\theta_x$ [mrad]', fontsize=40)
plt.ylabel(r'Flux [ph s$^{-1}$/0.1%BW]', fontsize=40)
plt.yscale('log')
plt.legend(fontsize=28)
plt.xticks(fontsize=28)
plt.yticks(fontsize=28)
plt.tight_layout()

# Figure 2: Relative flux
plt.figure(figsize=(10, 7))
plt.plot(xvals1_filtered, Fx2_filtered / Fx1_filtered, linewidth = 3, color = 'salmon', label=r'$\phi_{50\times\epsilon_0}/\phi_{\epsilon_0}$')
plt.plot(xvals1_filtered, Fx3_filtered / Fx1_filtered, linewidth = 3, color = 'lightskyblue', label=r'$\phi_{100\times\epsilon_0}/\phi_{\epsilon_0}$')
plt.xlabel(r'$\theta_x$ [mrad]', fontsize=40)
plt.ylabel('Purity', fontsize=40)
plt.legend(fontsize=36, loc = 'upper center')
plt.xticks(fontsize=28)
plt.yticks(fontsize=28)
plt.tight_layout()

# Figure 3: Integrated flux
plt.figure(figsize=(10, 7))
plt.plot(xvals1, np.cumsum(Fx1), linewidth = 3, color = 'limegreen', label=r'$\phi_{I}, ε_x = 0.160 nm.rad$')
plt.plot(xvals1, np.cumsum(Fx2), linewidth = 3, color = 'salmon', label=r'$\phi_{I}, ε_x = 8.0 nm.rad$')
plt.plot(xvals1, np.cumsum(Fx3), linewidth = 3, color = 'lightskyblue', label=r'$\phi_{I}, ε_x = 16.0 nm.rad$')
plt.xlabel(r'$\theta_{xmax}$ [mrad]', fontsize=40)
plt.ylabel(r'Flux in the aperture $\phi_{I}$ [ph s$^{-1}$/0.1%BW]', fontsize=40)
plt.yscale('log')
plt.legend(fontsize=28)
plt.xticks(fontsize=28)
plt.yticks(fontsize=28)
plt.tight_layout()

# Figure 4: Relative integrated flux
plt.figure(figsize=(10, 7))
plt.plot(xvals1, np.cumsum(Fx2) / np.cumsum(Fx1), linewidth = 3, color = 'salmon', label=r'$\int \phi_{50\times\epsilon_0}/\int \phi_{\epsilon_0}$')
plt.plot(xvals1, np.cumsum(Fx3) / np.cumsum(Fx1), linewidth = 3, color = 'lightskyblue', label=r'$\int \phi_{100\times\epsilon_0}/\int \phi_{\epsilon_0}$')
plt.ylabel('Purity in the aperture', fontsize=40)
plt.xlabel(r'$\theta_{xmax}$ [mrad]', fontsize=40)
plt.legend(fontsize=28)
plt.xticks(fontsize=28)
plt.yticks(fontsize=28)
plt.tight_layout()

plt.show()