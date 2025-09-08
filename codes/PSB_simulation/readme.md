# PSB Simulation Codes

This folder contains the source codes used for the **PSB (Proton Synchrotron Booster) simulations**.  
The scripts implement different approaches to beam dynamics, from a basic Kick and Cancel (KAC) scheme to matched bump creation and slope table generation.

---

## Contents

- **Basic KAC Simulation**  
  - Implements the **Kick and Cancel (KAC) scheme** for a beam.  
  - Defines and applies Python functions for **activation** and **deactivation**.  
  - Produces plots in:
    - The **x–y plane**
    - The **x–x’ phase space**  
  - Any data produced by this code can be further exploited. The included figures are two illustrative examples.

---

- **Matched Bump for Each Source Point**  
  - Creates a **bump** around each source point and generates corresponding visualization figures.  
  - Workflow:
    1. Finds the 4 closest correctors in the lattice for each source point.  
    2. Simulates the kicked bunch trajectory to determine **angle** and **position** at these correctors.  
    3. Applies constraints to create the bump.  
  - Includes a condition on the source point position:
    - Different dynamics apply if the kicker is **after** the source or **before** it.  
  - Specifically designed for simulations of kicks from **index 617 (corrector fk2)**, which required custom logic.  

---

- **Slopes Tables Generator**  
  - Generates the final **slopes tables** presented in the report.  
  - Extends the first code by also performing simulations in the **vertical plane**.  
  - Includes **linear regression** steps for preparing the final figures.  

---

## Usage Notes

1. Start with the **Basic KAC simulation** to understand the Kick and Cancel scheme.  
2. Use the **Matched bump code** to explore localized corrections and visualize their effects.  
3. Run the **Slopes tables generator** to reproduce the final figures and regression analysis.  

---

## Remarks

- The codes are modular and allow adaptation to different source points or corrector configurations.  
- Horizontal and vertical plane simulations are both supported (slopes generator).  
- The logic for index-specific kicks (e.g., **617 / fk2**) is implemented directly in the bump creation code.
