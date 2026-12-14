import serial
import time

# Configure the serial port (set to the correct port for your system)
# Use hardware flow control (RTS/CTS)
ser = serial.Serial('/dev/ttyS3', 115200, timeout=1, rtscts=True, dsrdtr=True)  # Updated to /dev/ttyS3 with flow control

def send_at_command(command, delay=5):
    """Function to send AT command and read response"""
    print(f"Sending command: {command}")
    ser.write((command + '\r\n').encode())  # Send the command
    time.sleep(delay)  # Wait for the command to be processed
    
    # Read the response from the device
    response = ser.read(ser.in_waiting).decode()  
    print(f"Raw response: {response}")  # Print raw response for debugging
    if response:
        print("Response: ", response)
    else:
        print("No response received.")

def main():
    # Turn off echo (initialization step)
    send_at_command('ATE0')  # Turn off echo (device won't echo back commands)

    # Send the AT commands
    send_at_command('AT')
    send_at_command('AT')
    send_at_command('AT')
    send_at_command('AT')

    send_at_command('AT+CRESET', delay=5)  # Reset command with a 10-second delay after sending it
    time.sleep(5)  # Wait for the SIM to be ready after reset
    send_at_command('AT+SWITCHSIM=0')  # Switch to SIM 0

    # Add a small delay after switching the SIM
    time.sleep(5)
    
    send_at_command('AT+CREG?', delay=2)  # Check registration status
    send_at_command('AT+CGDCONT=1,"IP","STNG"', delay=2)  # Set PDP context
    send_at_command('AT+CGPADDR')  

if __name__ == "__main__":
    main()

    # Close the serial connection
    ser.close()