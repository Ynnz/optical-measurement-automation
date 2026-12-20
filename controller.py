import socket
import csv
import matplotlib.pyplot as plt

HOST = "127.0.0.1"
PORT = 5002
TIMEOUT = 5.0
SCAN_STEP = 0.1

def send_command(client_socket, command):
    command_bytes = (command + "\n").encode("utf-8")
    client_socket.sendall(command_bytes)

    response_buffer = b""

    while b"\n" not in response_buffer:
        data = client_socket.recv(1024)

        if not data:
            raise ConnectionError("Simulator closed the connection")

        response_buffer += data

    response_bytes, _ = response_buffer.split(b"\n", 1)
    return response_bytes.decode("utf-8")

def scan_positions(client_socket):
    results = []

    for i in range(101):
        position = round(i * SCAN_STEP, 1)
        response = send_command(client_socket, f"MOVE {position}")        
        if response != "OK":
            raise RuntimeError(f"Movement to {position} failed: {response}")
        response = send_command(client_socket, "MEASURE")
        intensity = float(response)
        results.append((position, intensity))
        print(f"Position: {position:.1f}, Intensity: {intensity:.4f}")

    return results

def find_optimal_position(results):
    return max(results, key=lambda item: item[1])

def save_results(results, filename):
    with open(filename, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["position", "intensity"])
        writer.writerows(results)

def plot_results(results):
    positions = [item[0] for item in results]
    intensities = [item[1] for item in results]
    plt.figure(figsize=(8, 5))    
    plt.plot(positions, intensities, label="Measured intensity")
    plt.xlabel("Position")
    plt.ylabel("Optical intensity (a.u.)")
    plt.title("Automated Optical Measurement")
    best_position, best_intensity = find_optimal_position(results)
    plt.scatter(best_position, best_intensity, color="red",
                label="Optimal position", zorder=3)
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig("optical_scan.png", dpi=150)
    plt.close()        

def main():
    with socket.create_connection((HOST, PORT), timeout=TIMEOUT) as client_socket:
        print("Connected to device simulator")
        results = scan_positions(client_socket)
        best_position, best_intensity = find_optimal_position(results)
        print(f"Optimal position: {best_position:.1f}")
        print(f"Maximum intensity: {best_intensity:.4f}")

    save_results(results, "measurements.csv")
    plot_results(results)    

if __name__ == "__main__":
    main()

