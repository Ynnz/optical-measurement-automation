import sys
import subprocess
import socket
import time
import controller

def test_tcp_communication():
    test_port = 5003

    process = subprocess.Popen([
        sys.executable,
        "-c",
        f"import device_simulator; device_simulator.PORT = {test_port}; device_simulator.run_server()"
    ])

    try:
        deadline = time.monotonic() + 5.0
        while time.monotonic() < deadline:
            if process.poll() is not None:
                raise RuntimeError("Simulator failed to start")

            try:
                client_socket = socket.create_connection(
                    (controller.HOST, test_port), timeout=0.5
                )
            except OSError:
                time.sleep(0.1)
            else:
                break
        else:
            raise TimeoutError("Simulator startup timed out")
        
        with client_socket:
            client_socket.settimeout(controller.TIMEOUT)

            assert controller.send_command(client_socket, "MOVE 6.0") == "OK"  
            assert controller.send_command(client_socket, "GET_POSITION") == "6.0000"
            assert controller.send_command(client_socket, "MEASURE") == "100.0000"
            assert controller.send_command(client_socket, "MOVE 12.0") == \
                   "ERROR: Position out of range"
            results = controller.scan_positions(client_socket)
            assert len(results) == 101
            assert controller.find_optimal_position(results) == (6.0, 100.0)

    finally:
        process.terminate()
        process.wait(timeout=5)






