import at
import numpy as np
from scipy.stats import linregress
import matplotlib.pyplot as plt

# Load ring lattice
ring = at.load_mat('C:\\Tragus\\toPaul\\SLS2_lattice.mat')
tune = 0.25
at.fit_tune(ring, at.get_uint32_index(ring, 'QP1'), at.get_uint32_index(ring, 'QP2'), [tune, tune])  # Command to force tune values

# Variables
corrector_fk2_index = 617
N_turns_kick= 1
N_turns_unkicked = 1
N_turns_counterkick = 1
N_turns_tracked = 1
N_total= N_turns_kick+ N_turns_unkicked+N_turns_counterkick+N_turns_tracked
X11MA_index = 3870
beam_line_name = 'PolLux'
# Functions
def fk2_activation(ring, kick_angle_x, kick_angle_y):
    at.set_value_refpts(ring, refpts=corrector_fk2_index, attrname='KickAngle', attrvalues=kick_angle_x, index=0)
    at.set_value_refpts(ring, refpts=corrector_fk2_index, attrname='KickAngle', attrvalues=kick_angle_y, index=1)

def fk2_deactivation(ring):
    at.set_value_refpts(ring, refpts=corrector_fk2_index, attrname='KickAngle', attrvalues=0, index=0)
    at.set_value_refpts(ring, refpts=corrector_fk2_index, attrname='KickAngle', attrvalues=0, index=1)

# Initialize
orbit0, orbit = ring.find_orbit6(refpts=np.arange(len(ring) + 1))
x_0 = orbit[0, :]

# Ranges for kick angles
kick_angles = np.linspace(0, 5e-5, 100)

# Data storage
positions_x = []
positions_y = []
positions_x_per_turn = np.zeros((len(kick_angles), N_total))  
positions_y_per_turn = np.zeros((len(kick_angles), N_total))  
angles_x_per_turn = np.zeros((len(kick_angles), N_total))  
angles_y_per_turn = np.zeros((len(kick_angles), N_total))  

# Simulation
for i, kick_angle_x in enumerate(kick_angles):
    fk2_activation(ring, kick_angle_x, 0)
    trajectory_1st_turn_kick, _, _ = at.lattice_track(ring, x_0, nturns=N_turns_kick, refpts=np.arange(len(ring) + 1))
    fk2_deactivation(ring)
    trajectory_unkicked_N_turns, _, _ = at.lattice_track(ring, trajectory_1st_turn_kick[:, 0, -1, -1], nturns=N_turns_unkicked, refpts=np.arange(len(ring) + 1))
    positions_x.append(np.max(trajectory_unkicked_N_turns[0, 0, X11MA_index, :]))

    positions_x_per_turn[i, 0] = trajectory_1st_turn_kick[0, 0, X11MA_index, -1]
    angles_x_per_turn[i, 0] = trajectory_1st_turn_kick[1, 0, X11MA_index, -1]

    for turn in range(N_turns_unkicked):
        positions_x_per_turn[i, turn + 1] = trajectory_unkicked_N_turns[0, 0, X11MA_index, turn]
        angles_x_per_turn[i, turn + 1] = trajectory_unkicked_N_turns[1, 0, X11MA_index, turn]

    # Perform simulation for the additional turn with fk2 activation
    fk2_activation(ring, kick_angle_x, 0)
    trajectory_kicked_N_turns, _, _ = at.lattice_track(ring, trajectory_unkicked_N_turns[:, 0, -1, -1], nturns=N_turns_counterkick, refpts=np.arange(len(ring) + 1))
    fk2_deactivation(ring)
    trajectory_tracked, _, _ = at.lattice_track(ring, trajectory_kicked_N_turns[:, 0, -1, -1], nturns=N_turns_tracked, refpts=np.arange(len(ring) + 1))
    positions_x_per_turn[i, N_turns_unkicked + N_turns_kick] = trajectory_kicked_N_turns[0, 0, X11MA_index, 0]
    angles_x_per_turn[i, N_turns_unkicked + N_turns_kick] = trajectory_kicked_N_turns[1, 0, X11MA_index, 0]
    positions_x_per_turn[i, N_turns_unkicked + N_turns_kick + N_turns_counterkick] = trajectory_tracked[0, 0, X11MA_index, 0]
    angles_x_per_turn[i, N_turns_unkicked + N_turns_kick + N_turns_counterkick] = trajectory_tracked[1, 0, X11MA_index, 0]


for i, kick_angle_y in enumerate(kick_angles):
    fk2_activation(ring, 0, kick_angle_y)
    trajectory_1st_turn_kick, _, _ = at.lattice_track(ring, x_0, nturns=N_turns_kick, refpts=np.arange(len(ring) + 1))
    fk2_deactivation(ring)
    trajectory_unkicked_N_turns, _, _ = at.lattice_track(ring, trajectory_1st_turn_kick[:, 0, -1, -1], nturns=N_turns_unkicked, refpts=np.arange(len(ring) + 1))
    positions_y.append(trajectory_unkicked_N_turns[2, 0, X11MA_index, -1])

    positions_y_per_turn[i, 0] = trajectory_1st_turn_kick[2, 0, X11MA_index, -1]
    angles_y_per_turn[i, 0] = trajectory_1st_turn_kick[3, 0, X11MA_index, -1]

    for turn in range(N_turns_unkicked):
        positions_y_per_turn[i, turn + 1] = trajectory_unkicked_N_turns[2, 0, X11MA_index, turn]
        angles_y_per_turn[i, turn + 1] = trajectory_unkicked_N_turns[3, 0, X11MA_index, turn]

    # Perform simulation for the additional turn with fk2 activation
    fk2_activation(ring, 0, kick_angle_y)
    trajectory_kicked_N_turns, _, _ = at.lattice_track(ring, trajectory_unkicked_N_turns[:, 0, -1, -1], nturns=N_turns_counterkick, refpts=np.arange(len(ring) + 1))
    fk2_deactivation(ring)
    trajectory_tracked, _, _ = at.lattice_track(ring, trajectory_kicked_N_turns[:, 0, -1, -1], nturns=N_turns_tracked, refpts=np.arange(len(ring) + 1))
    positions_y_per_turn[i, N_turns_unkicked + 1] = trajectory_kicked_N_turns[2, 0, X11MA_index, 0]
    angles_y_per_turn[i, N_turns_unkicked + 1] = trajectory_kicked_N_turns[3, 0, X11MA_index, 0]
    positions_y_per_turn[i, N_turns_unkicked + N_turns_kick + N_turns_counterkick] = trajectory_tracked[2, 0, X11MA_index, 0]
    angles_y_per_turn[i, N_turns_unkicked + N_turns_kick + N_turns_counterkick] = trajectory_tracked[3, 0, X11MA_index, 0]

# Calculate slopes for each turn
slopes_x = []
slopes_y = []
slopes_x_angle = []
slopes_y_angle = []

for turn in range(N_total):  # Include the initial kick turn and the additional kick turn
    slope_x, _, _, _, _ = linregress(kick_angles, positions_x_per_turn[:, turn])
    slope_y, _, _, _, _ = linregress(kick_angles, positions_y_per_turn[:, turn])
    slope_x_angle, _, _, _, _ = linregress(kick_angles, angles_x_per_turn[:, turn])
    slope_y_angle, _, _, _, _ = linregress(kick_angles, angles_y_per_turn[:, turn])
    slopes_x.append(slope_x)
    slopes_y.append(slope_y)
    slopes_x_angle.append(slope_x_angle)
    slopes_y_angle.append(slope_y_angle)

# Prepare data for export
data = np.zeros((5, N_total+1), dtype=object)  # Include the initial kick turn and the additional kick turn
data[0, 0] = "Turn / Slopes"
for turn in range(N_total):  # Include the initial kick turn and the additional kick turn
    data[0, turn + 1] = f"Turn {turn + 1}"
data[1, 0] = "x/theta"
data[2, 0] = "x'/theta"
data[3, 0] = "y/theta"
data[4, 0] = "y'/theta"

for turn in range(N_total):  # Include the initial kick turn and the additional kick turn
    data[1, turn + 1] = f"{slopes_x[turn]:.2f}"
    data[2, turn + 1] = f"{slopes_x_angle[turn]:.2f}"
    data[3, turn + 1] = f"{slopes_y[turn]:.2f}"
    data[4, turn + 1] = f"{slopes_y_angle[turn]:.2f}"

# Save to txt file

file_path = fr'C:\Tragus\Codes\5th week\shift & angle data, {beam_line_name}, tune {tune}.txt'
np.savetxt(file_path, data, fmt='%s', delimiter='\t')

# Print confirmation
print(f"Data exported successfully to {file_path}")
