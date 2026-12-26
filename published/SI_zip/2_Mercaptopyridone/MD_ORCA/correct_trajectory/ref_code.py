import numpy as np
import re

# ---------------------------
# XYZ PARSER (single structure)
# ---------------------------
def parse_xyz(filename):
    with open(filename, "r") as f:
        lines = f.readlines()

    natoms = int(lines[0].strip())
    geom_lines = lines[2:2 + natoms]

    atoms = []
    for line in geom_lines:
        parts = re.split(r'\s+', line.strip())
        elem = parts[0]
        xyz = np.array(list(map(float, parts[1:4])))
        atoms.append((elem, xyz))

    return atoms


# ---------------------------
# MULTI-FRAME TRAJECTORY PARSER
# ---------------------------
def read_trajectory(filename):
    frames = []

    with open(filename, "r") as f:
        lines = f.readlines()

    i = 0
    while i < len(lines):
        if lines[i].strip() == "":
            i += 1
            continue

        natoms = int(lines[i].strip())
        geom_lines = lines[i + 2:i + 2 + natoms]

        frame = []
        for line in geom_lines:
            parts = re.split(r'\s+', line.strip())
            elem = parts[0]
            xyz = np.array(list(map(float, parts[1:4])))
            frame.append((elem, xyz))

        frames.append(frame)
        i += 2 + natoms

    return frames


# ---------------------------
# WRITE XYZ TRAJECTORY
# ---------------------------
def write_trajectory(frames, filename):
    with open(filename, "w") as f:
        for i, frame in enumerate(frames):
            f.write(f"{len(frame)}\n")
            f.write(f"corrected frame {i}\n")
            for elem, r in frame:
                f.write(f"{elem:2s} {r[0]: .10f} {r[1]: .10f} {r[2]: .10f}\n")


# ---------------------------
# DIFFERENCE VECTOR
# ---------------------------
def compute_diff(ref, opt):
    diff_vectors = []

    for (e1, r_ref), (e2, r_opt) in zip(ref, opt):
        if e1 != e2:
            raise ValueError(f"Atom mismatch: {e1} vs {e2}")
        diff_vectors.append(r_ref - r_opt)

    return diff_vectors


# ---------------------------
# APPLY CORRECTION
# ---------------------------
def apply_correction(frame, diff_vectors):
    corrected = []

    for (elem, r), d in zip(frame, diff_vectors):
        corrected.append((elem, r + d))

    return corrected


# ---------------------------
# MAIN WORKFLOW
# ---------------------------
def main():

    # --- input files ---
    ref_file = "REF.xyz"
    opt_file = "OPT.xyz"
    traj_file = "traj_mol_sm.xyz"

    # --- load structures ---
    ref = parse_xyz(ref_file)
    opt = parse_xyz(opt_file)

    # --- compute Δr = REF - OPT ---
    diff_vectors = compute_diff(ref, opt)

    # --- load trajectory ---
    traj = read_trajectory(traj_file)

    # --- correct trajectory ---
    corrected_traj = []

    for frame in traj:
        corrected = apply_correction(frame, diff_vectors)
        corrected_traj.append(corrected)

    # --- write output ---
    write_trajectory(corrected_traj, "traj_mol_sm_corrected.xyz")

    print("Done: corrected trajectory written -> traj_mol_sm_corrected.xyz")


# ---------------------------
if __name__ == "__main__":
    main()
