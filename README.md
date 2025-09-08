# PSI Internship Project – Electron Beam Simulations (SLS 2.0)

This repository gathers the work carried out during my research internship at the **Paul Scherrer Institute (PSI)**, within the framework of the **Swiss Light Source (SLS 2.0)** upgrade project.  

The project focused on:
- Simulating **electron beam deviation methods**, in particular the **PPRE (Parallel Partial Resonance Excitation)** technique.  
- Implementing beam dynamics studies such as **PSB (Kick & Cancel scheme)**.  
- Processing and analyzing **flux and emittance data** using the **SPECTRA** software.  
- Producing figures and a detailed final report documenting the methodology, results, and physical interpretation.  

---

## Repository Structure

**Folder tree:**
PSI_Project/
│
├── codes/
│ ├── PPRE/ # PPRE simulation generators & readers
│ ├── PSB/ # PSB (Kick & Cancel scheme) simulations
│ └── Spectra/ # Codes to process SPECTRA output files
│
├── figures/
│ ├── PPRE/ # Key figures from PPRE simulations
│ └── PSB/ # Figures from PSB simulations
│
└── doc/
└── Final_Report.pdf # Full scientific report of the project

---

## Key Elements

### Codes
- **PPRE**  
  Contains the main simulation codes for studying the PPRE method, both generators and readers.  
  The simulations investigate electron deviation as a function of excitation frequencies.  

- **PSB**  
  Codes implementing the **Kick and Cancel scheme** for beam control.  
  Includes trajectory visualizations, matched bump generation, and slopes tables.  

- **Spectra**  
  Scripts to read `.txt` files exported from **SPECTRA** (specialized software for storage ring flux & emittance).  
  Includes examples for **undulators** (2D mesh flux) and **bending magnets** (1D integrated flux).  

### Figures
- **PPRE Diagram**  
  Illustrates the **principle of electron deviation** in the PPRE method.  

- **Flux for each theta U18 (edited)**  
  Shows the **photon flux** of different electron bunches as a function of the **deviation angle**.  

➡All figures are explained in detail in the final report.  

### Documentation
- **Final Report** (`doc/Final_Report.pdf`)  
  Complete scientific document containing:  
  - Theoretical background  
  - Description of simulation methods  
  - Analysis of results  
  - Detailed explanation of figures  

---

## Remarks

- The project combines **accelerator physics**, **beam dynamics simulations**, and **numerical data analysis**.  
- Codes may require long computation times (e.g., several hours for full PPRE runs).  
- The **report** is the main reference to understand the physical context and results of each simulation.  
