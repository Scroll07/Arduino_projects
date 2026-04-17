import serial
from serial.tools.list_ports import comports
import time

ports = list(comports())
arduino_port = [port.device for port in ports if "Serial" in port.description]
if not arduino_port:
    raise ValueError("There is no arduino port")

console = serial.Serial(arduino_port[0], 115200, timeout=1)
time.sleep(2)

while True:
    #response = console.readline().decode('utf-8').strip()
    #if response:
    #    print(f'[Serial] {response}')

    user_input = input("Ввод: ")
    if user_input == "exit":
        break
    
    console.write((user_input + "\n").encode("utf-8"))


console.close()


