def average_xyz(filename):
    with open(filename, "r") as f:
        lines = f.readlines()

    i = 0
    n_atoms = int(lines[i].strip())
    
    symbols = []
    coords_sum = []
    n_frames = 0

    while i < len(lines):
        # Anzahl Atome
        n_atoms = int(lines[i].strip())
        i += 1

        # Kommentarzeile überspringen
        i += 1

        frame_coords = []

        for j in range(n_atoms):
            parts = lines[i].split()
            symbol = parts[0]
            x, y, z = map(float, parts[1:4])

            if n_frames == 0:
                symbols.append(symbol)
                coords_sum.append([0.0, 0.0, 0.0])

            coords_sum[j][0] += x
            coords_sum[j][1] += y
            coords_sum[j][2] += z

            i += 1

        n_frames += 1

    # Mittelwert berechnen
    avg_coords = [
        [c / n_frames for c in atom]
        for atom in coords_sum
    ]

    return symbols, avg_coords


def write_xyz(symbols, coords, outfile="avg.xyz"):
    with open(outfile, "w") as f:
        f.write(f"{len(symbols)}\n")
        f.write("averaged structure\n")
        for s, (x, y, z) in zip(symbols, coords):
            f.write(f"{s} {x:.10f} {y:.10f} {z:.10f}\n")


# Nutzung
symbols, avg_coords = average_xyz("traj.xyz")
write_xyz(symbols, avg_coords)
