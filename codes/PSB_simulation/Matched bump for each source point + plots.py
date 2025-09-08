import at
import numpy as np
import matplotlib.pyplot as plt

#Load ring lattice
ring = at.load_mat('C:\\Tragus\\toPaul\\SLS2_lattice.mat')
s_positions = at.get_s_pos(ring, refpts=np.arange(len(ring)+1))
at.fit_tune(ring, at.get_uint32_index(ring, 'QP1'), at.get_uint32_index(ring,'QP2'), [0.25,0.22]) #tune fit to 0.25
defaultorbit0, defaultorbit = ring.find_orbit6(refpts=np.arange(len(ring)+1))
elemdata0, ringdata, elemdata = at.get_optics(ring, refpts=len(ring), dp=0)
x_0=defaultorbit[0, :]

kick_angle_x = 1e-6  
kick_angle_y = 0  
corrector_fk2_index = 617
source_names = 'src_str_m' #specify the source point type (either : 'src_str_s', 'src_str_m', 'src_str_l', 'src_dip')


# Trajectory simulation function, useless
def trajectory_simulation(ring, x_0, N_turns):
    trajectory = at.lattice_pass(ring, x_0, refpts=np.arange(len(ring) + 1), nturns=N_turns)
    coordinates=trajectory[:,0,-1,-1]
    return trajectory, coordinates

#get orbit function, useless
def orbit_function(ring):
    orbit0, orbit = ring.find_orbit6(refpts=np.arange(len(ring)+1))
    return orbit0, orbit

# Function to determine the desired sources indices
def source_indices(ring, source_names):
    source_indices = []
    for i, elem in enumerate(ring):
        if elem.FamName in source_names:
            source_indices.append(i)
    return source_indices

#Function to find correctors around a source point
def corrector_detection(ring, source_index):
    correctors_before = []
    correctors_after = []
    
    i = source_index - 1
    while i >= 0 and len(correctors_before) < 2: #up to 2 correctors before
        #not hasattr is used to avoid picking a corrector already used for another source
        if isinstance(ring[i], at.elements.Corrector) and not hasattr(ring[i], 'is_added_kicker') and getattr(ring[i], 'FamName', None) == 'ch': 
            correctors_before.insert(0, i)  
        i -= 1
    
    i = source_index + 1
    while i < len(ring) and len(correctors_after) < 2: #2 correctors after
        if isinstance(ring[i], at.elements.Corrector) and not hasattr(ring[i], 'is_added_kicker') and getattr(ring[i], 'FamName', None) == 'ch':
            correctors_after.append(i)
        i += 1
    
    return correctors_before, correctors_after

def find_correctors_around_sources(ring, source_names): #link between find correctors and sources
    source_idxs = source_indices(ring, source_names)
    results = []
    
    for source_index in source_idxs:
        correctors_before, correctors_after = corrector_detection(ring, source_index)
        results.append({
            'source_index': source_index,
            'correctors_before': correctors_before,
            'correctors_after': correctors_after
        })
        
    
    return results

def bump_matching_func(ring, source_index, correctors_before, correctors_after, bump_height, bump_angle):
    constraints = at.OrbitConstraints(ring)
    constraints.add(bump_height, refpts=source_index, index=0)
    constraints.add(bump_angle, refpts=source_index, index=1)
    constraints.add(defaultorbit[correctors_after[1]+1, 0], refpts=correctors_after[1]+1, index=0)
    constraints.add(defaultorbit[correctors_after[1]+1, 1], refpts=correctors_after[1]+1, index=1)
    all_constraints=[constraints]   

    all_kickers_vars=[]
    correctors_indexs=correctors_before+correctors_after
    for var in correctors_indexs:
        all_kickers_vars.append(at.ElementVariable(refpts=var, attname='KickAngle', index=0, name=f'Corrector {var}')) #Les variables sont ok comme ca
    new_ring = at.match(ring, all_kickers_vars, all_constraints, method='trf')
    return new_ring

def fk2_activation():
    at.set_value_refpts(ring, refpts=corrector_fk2_index, attrname='KickAngle', attrvalues=kick_angle_x, index=0)
    at.set_value_refpts(ring, refpts=corrector_fk2_index, attrname='KickAngle', attrvalues=kick_angle_y, index=1)

def fk2_deactivation():
    at.set_value_refpts(ring, refpts=corrector_fk2_index, attrname='KickAngle', attrvalues=0, index=0)
    at.set_value_refpts(ring, refpts=corrector_fk2_index, attrname='KickAngle', attrvalues=0, index=1)


#Function for source points after kicker
def plot_kick_before_source(source_index, correctors_before, correctors_after, bumpedorbit, defaultorbit, kicked_trajectory1stturn, unkicked_trajectory2ndturn, counter_kicked_trajectory_3rd_turn):
    fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(18, 10))
    
    # Add vertical lines for each subplot
    for ax in [ax1, ax2, ax3, ax4]:
        ax.axvline(x=at.get_s_pos(ring, source_index), color='red', linestyle='--', label=f'Source point')
        for i, corrector in enumerate(correctors_before + correctors_after):
            label = f'Correctors responsible for constant bump' if i == 0 else "_nolegend_"
            ax.axvline(x=at.get_s_pos(ring,corrector), color='green', linestyle='--', label=label, linewidth=0.5)
    
    # Plot the curves
    ax1.plot(s_positions, bumpedorbit[:, 0] - defaultorbit[:, 0]) #impact of the bump alone
    ax2.plot(s_positions, bumpedorbit[:, 0] + kicked_trajectory1stturn[0, 0, :, 0] - 2 * defaultorbit[:, 0]) #impact of kicker + bump - default orbit on turn 1
    ax3.plot(s_positions, bumpedorbit[:, 0] + unkicked_trajectory2ndturn[0, 0, :, 0] - 2 * defaultorbit[:, 0]) #same for turn 2
    ax4.plot(s_positions, bumpedorbit[:, 0] + counter_kicked_trajectory_3rd_turn[0, 0, :, 0] - 2 * defaultorbit[:, 0]) #same for turn 3
    
    # Adjust labels and legend sizes
    for ax in [ax1, ax2, ax3, ax4]:
        ax.set_xlabel('S position(m)', fontsize = 40)
        ax.set_ylabel(r'$\Delta x [\mu m]$', fontsize=40)
        ax.tick_params(axis='both', fontsize= 28)
        ax.legend()

    plt.tight_layout()

#Function for source points before kicker
def plot_kick_after_source(source_index, correctors_before, correctors_after, bumpedorbit, defaultorbit, kicked_trajectory1stturn, unkicked_trajectory2ndturn, counter_kicked_trajectory_3rd_turn):
    fig, (ax1, ax2, ax3, ax4) = plt.subplots(4, 1, figsize=(18, 10))
    
    for ax in [ax1, ax2, ax3, ax4]:
        ax.axvline(x=at.get_s_pos(ring, source_index), color='red', linestyle='--', label=f'Source point')
        for i, corrector in enumerate(correctors_before + correctors_after):
            label = f'Correctors responsible for constant bump' if i == 0 else "_nolegend_"
            ax.axvline(x=at.get_s_pos(ring,corrector), color='green', linestyle='--', label=label, linewidth=0.5)
    
    ax1.plot(bumpedorbit[:, 0] - defaultorbit[:, 0]) 
    ax2.plot(bumpedorbit[:, 0] + kicked_trajectory1stturn[0, 0, :, 0] - 2 * defaultorbit[:, 0])
    ax3.plot(bumpedorbit[:, 0] + unkicked_trajectory2ndturn[0, 0, :, 0] - 2 * defaultorbit[:, 0])
    ax4.plot(bumpedorbit[:, 0] + counter_kicked_trajectory_3rd_turn[0, 0, :, 0] - 2 * defaultorbit[:, 0])
    
    for ax in [ax1, ax2, ax3, ax4]:
        ax.set_xlabel('S Position (m)')
        ax.set_ylabel('Displacement')
        ax.tick_params(axis='both')
        ax.legend()

    plt.tight_layout()


def main():
    fk2_activation()
    kicked_trajectory1sturn, coordinates_after_1stkicked_turn=trajectory_simulation(ring, x_0, 1)
    fk2_deactivation()
    unkicked_trajectory2ndturn, coordinates_after_2ndunkicked_turn=trajectory_simulation(ring, coordinates_after_1stkicked_turn, 1)
    fk2_activation()
    counter_kicked_trajectory_3rd_turn, coordinates_after_3rdkicked_turn = trajectory_simulation(ring, coordinates_after_2ndunkicked_turn, 1)
    fk2_deactivation()
    index_results = find_correctors_around_sources(ring, source_names)
    for result in index_results:
        source_index = result['source_index']
        correctors_before = result['correctors_before']
        correctors_after = result['correctors_after']
        
        # Check if the particle was kicked
        if np.abs(kicked_trajectory1sturn[0, 0, source_index, 0] - defaultorbit[source_index, 0]) > 1e-6:
            # Particle was kicked, do matching at the first turn
            bump_height = -(kicked_trajectory1sturn[0, 0, source_index, 0] - defaultorbit[source_index, 0])
            bump_angle = -kicked_trajectory1sturn[1, 0, source_index, 0]
            new_ring=bump_matching_func(ring, source_index, correctors_before, correctors_after, bump_height, bump_angle)
            bumped_orbit0, bumped_orbit = orbit_function(new_ring)
            plot_kick_before_source(source_index, correctors_before, correctors_after, bumped_orbit, defaultorbit, kicked_trajectory1sturn, unkicked_trajectory2ndturn, counter_kicked_trajectory_3rd_turn)
        else:
            # Particle was not kicked, check the second turn
            bump_height = -(unkicked_trajectory2ndturn[0, 0, source_index, 0])
            bump_angle = -unkicked_trajectory2ndturn[1, 0, source_index, 0]
            new_ring=bump_matching_func(ring, source_index, correctors_before, correctors_after, bump_height, bump_angle)
            bumped_orbit0, bumped_orbit = orbit_function(new_ring)
            plot_kick_after_source(source_index, correctors_before, correctors_after, bumped_orbit, defaultorbit, kicked_trajectory1sturn, unkicked_trajectory2ndturn, counter_kicked_trajectory_3rd_turn)
    plt.show()
    
main()