import socket
import math

HOST = "127.0.0.1"
PORT = 5002
OPTIMAL_POSITION = 6.0
MAX_INTENSITY = 100.0
SIGMA = 1.5

position = 0.0

def calculate_intensity(position):
    distance = position - OPTIMAL_POSITION
    exponent = -(distance ** 2) / (2 * SIGMA ** 2)
    return MAX_INTENSITY * math.exp(exponent)

def handle_command(command):
    global position
    parts = command.split()
    if not parts:
        return "ERROR: Empty command"
    action = parts[0]    
    if action == "MOVE":
        if len(parts) != 2:
            return "ERROR: MOVE requires one position argument"   
         
        try:
            target_position = float(parts[1])
        except ValueError:
            return "ERROR: Invalid position"   
         
        if not (0.0 <= target_position <= 10.0):
            return "ERROR: Position out of range"
        
        position = target_position

        return "OK"
    
    elif action == "MEASURE":
        if len(parts) != 1:
            return "ERROR: MEASURE takes no arguments"
        
        intensity = calculate_intensity(position)
        return f"{intensity:.4f}"
    
    elif action == "GET_POSITION":
        if len(parts) != 1:
            return "ERROR: GET_POSITION takes no arguments"
        return f"{position:.4f}"
    else:
        return "ERROR: Unknown command"
    
def run_server():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
        server_socket.bind((HOST, PORT))
        server_socket.listen(1)    
        print(f"Device simulator listening on {HOST}:{PORT}")
        while True:
            client_socket, client_address = server_socket.accept()

            with client_socket:
                print(f"Controller connected from {client_address}")

                buffer = b""

                while True:
                    data = client_socket.recv(1024)

                    if not data:
                        break         

                    buffer += data

                    while b"\n" in buffer:
                        command_bytes, buffer = buffer.split(b"\n", 1)
                        command = command_bytes.decode("utf-8")
                        response = handle_command(command)
                        response_bytes = (response + "\n").encode("utf-8")
                        client_socket.sendall(response_bytes)

if __name__ == "__main__":
    run_server()                                                                        