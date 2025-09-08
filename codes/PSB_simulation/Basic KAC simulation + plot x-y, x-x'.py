import at
import numpy as np
import matplotlib.pyplot as plt

# Load ring lattice
ring = at.load_mat('C:\\Tragus\\toPaul\\SLS2_lattice.mat')
at.fit_tune(ring, at.get_uint32_index(ring, 'QP1'), at.get_uint32_index(ring,'QP2'), [0.25,0.22]) #Tune fit

# Parameters
corrector_fk2_index = 617
Nparts = 50
source_point_index=5340
refpoints = np.arange(len(ring) + 1)
kick_angle_x = 5e-5
kick_angle_y = 0

# Kicker functions
def fk2_activation(ring, kick_angle_x, kick_angle_y):
    at.set_value_refpts(ring, refpts=corrector_fk2_index, attrname='KickAngle', attrvalues=kick_angle_x, index=0)
    at.set_value_refpts(ring, refpts=corrector_fk2_index, attrname='KickAngle', attrvalues=kick_angle_y, index=1)

def fk2_deactivation(ring):
    at.set_value_refpts(ring, refpts=corrector_fk2_index, attrname='KickAngle', attrvalues=0, index=0)
    at.set_value_refpts(ring, refpts=corrector_fk2_index, attrname='KickAngle', attrvalues=0, index=1)

#Ring params
orbit0, orbit = ring.find_orbit6(refpts=np.arange(len(ring) + 1))
x_0 = orbit[0, :]
sigma_matrix = at.sigma_matrix(ring,emity=10e-12)
beam = at.beam(nparts=Nparts, sigma=sigma_matrix)

#KAC Scheme
fk2_activation(ring, kick_angle_x, kick_angle_y)#First kick
kicked_beam1, _, _ = at.lattice_track(ring, beam, nturns=1, refpts=refpoints)#traj for 1 turn
fk2_deactivation(ring)#Kicker turned off
kicked_beam2, _, _ = ring.track(kicked_beam1[:, :, -1, -1], nturns=1, refpts=refpoints)#traj for second turn
fk2_activation(ring, kick_angle_x, kick_angle_y)#Counter kick
kicked_beam3, _, _ = ring.track(kicked_beam2[:, :, -1, -1], nturns=1, refpts=refpoints)#traj third turn
fk2_deactivation(ring)#turned off 
kicked_beam4, _, _ = ring.track(kicked_beam3[:, :, -1, -1], nturns=1, refpts=refpoints)#Could be more turns, 1 only for plot clarity
kickedbeam=np.concatenate((kicked_beam1, kicked_beam2, kicked_beam3, kicked_beam4), axis=-1)#combination of all trajs

#Get values from respective x position, x angle and y position
x_values = kickedbeam[0, :, source_point_index, :] * 1e6 
x_prime_values = kickedbeam[1, :, source_point_index, :] * 1e6 
y_values = kickedbeam[2, :, source_point_index, :] * 1e6 


markers = ['o', 's', 'D', '^', 'v', 'p']

plt.figure()
for turn in range(4): #adapt the number to the number of turns simulated
    plt.scatter(x_values[:, turn], x_prime_values[:, turn], s=100, label=f'turn {turn+1}', marker=markers[turn], alpha=0.7)
plt.xlabel('x [μm]', fontsize=40)
plt.ylabel("x' [μrad]", fontsize=40)
plt.grid(True, which='both', linestyle='--', linewidth=0.5)
plt.tick_params(axis='both', which='major', labelsize=30)
plt.legend(fontsize=32)
plt.xlim(-200, 200)  
plt.ylim(-70, 70)    

plt.figure()
for turn in range(4):  
    plt.scatter(x_values[:, turn], y_values[:, turn], s=100, label=f'turn {turn+1}', marker=markers[turn], alpha=0.7)
plt.xlabel('x [μm]', fontsize=40)
plt.ylabel("y [μm]", fontsize=40)
plt.grid(True, which='both', linestyle='--', linewidth=0.5)
plt.tick_params(axis='both', which='major', labelsize=30)
plt.legend(fontsize=32)
plt.xlim(-200, 200)  
plt.ylim(-12, 12)    
plt.show()
