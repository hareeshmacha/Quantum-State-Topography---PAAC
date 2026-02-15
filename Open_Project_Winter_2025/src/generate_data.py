import numpy as np
import os
import argparse
from data import ShadowDataset

def generate_and_save(args):
    print(f"Generating data for n_qubits={args.n_qubits}...")
    
    # Generate Training Data
    dataset = ShadowDataset(size=args.train_size, n_qubits=args.n_qubits, n_shots=args.n_shots)
    data_list = dataset.data # list of (noisy, clean)
    
    noisy_list = [d[0] for d in data_list]
    clean_list = [d[1] for d in data_list]
    
    noisy_arr = np.array(noisy_list)
    clean_arr = np.array(clean_list)
    
    os.makedirs(args.output_dir, exist_ok=True)
    train_path = os.path.join(args.output_dir, "train.npz")
    np.savez(train_path, noisy=noisy_arr, clean=clean_arr)
    print(f"Saved training data to {train_path}")
    
    # Generate Validation Data (smaller)
    val_size = int(args.train_size * 0.2)
    val_dataset = ShadowDataset(size=val_size, n_qubits=args.n_qubits, n_shots=args.n_shots)
    val_data_list = val_dataset.data
    
    v_noisy = np.array([d[0] for d in val_data_list])
    v_clean = np.array([d[1] for d in val_data_list])
    
    val_path = os.path.join(args.output_dir, "val.npz")
    np.savez(val_path, noisy=v_noisy, clean=v_clean)
    print(f"Saved validation data to {val_path}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--n_qubits", type=int, default=1)
    parser.add_argument("--train_size", type=int, default=1000)
    parser.add_argument("--n_shots", type=int, default=1000)
    parser.add_argument("--output_dir", type=str, default="../data")
    
    args = parser.parse_args()
    generate_and_save(args)
