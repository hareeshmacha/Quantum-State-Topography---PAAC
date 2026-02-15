# Assignment 6: Final Project Documentation and Conclusion

## Project Overview
This repository contains the consolidated work for the "Physics-Aware AI for Quantum Technology" course (Winter 2025). The project focuses on **Quantum State Tomography (QST)** using **Machine Learning (ML)** techniques, specifically implementing **Classical Shadows** and **Transformer-based** density matrix reconstruction.

## Problem Statement
Quantum State Tomography is identifying a quantum state from measurements. Standard QST requires exponentially many measurements. This project explores using **ML and Neural Networks** to reconstruct density matrices from fewer measurements, ensuring physical validity (Hermiticity, PSD, Unit Trace).

## Methodology
The capability of a Transformer-based architecture to learn the mapping from measurement data (Pauli or SIC-POVM) to the Cholesky factor $L$ of the density matrix $\rho = L L^\dagger$ is investigated.

**Key Techniques:**
- **Classical Shadows:** Efficient snapshots of quantum states.
- **Attention Mechanism:** To capture correlations in measurement data.
- **Cholesky Decomposition:** enforcing physical constraints by design.

## Repository Structure
The project is organized as follows:

```
Open_Project_Winter_2025/
|-- data/           # Datasets (if any)
|-- models/         # Trained model checkpoints
|-- notebooks/      # Jupyter notebooks for Assignments 1-5
|-- src/            # Modular Python source code (training, models, data)
|-- results/        # Evaluation plots, tables, and metrics
|-- docs/           # Additional documentation and images
|-- report.pdf      # Final consolidated report
|-- README.md       # This file
```

## Workflow
1.  **Data Generation:** Simulating quantum states and measurements (Pauli/SIC-POVM).
2.  **Model Training:** Training the Transformer model to predict $L$.
3.  **Evaluation:** Computing Fidelity, Trace Distance, and checking physical validity.
4.  **Analysis:** scalability constraints and efficiency.

## Key Results
- **High Fidelity:** Achieved > 99% fidelity for single-qubit states.
- **Physical Validity:** 100% of reconstructed matrices are valid density matrices.

## How to Run
1.  Install dependencies: `pip install -r requirements.txt` (if available) or standard ML stack (torch, numpy, qutip).
2.  Navigate to `src/`.
3.  Run training: `python train.py`
4.  Explore notebooks in `notebooks/` for step-by-step analysis.

## References
- [Classical Shadows (Huang et al., 2020)](https://arxiv.org/abs/2002.08953)
- Attention Is All You Need (Vaswani et al., 2017)
