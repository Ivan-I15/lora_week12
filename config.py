import time
import serial
import sys

def hexd(b:bytes) -> str:
    return ' '.join(f"{x:02x}" for x in b)

def open_serial(port, baud=9600):
    ser = serial.Serial(port, baud, timeout=0.5)
    time.sleep(0.05)
    ser.reset_input_buffer()
    ser.reset_output_buffer()
    return ser

def send_cmd(ser, cmd:bytes, wait=0.1):
    ser.reset_input_buffer()
    ser.reset_output_buffer()
    ser.write(cmd)
    ser.flush()
    time.sleep(wait)
    resp = ser.read(64)
    return resp

def read_register(ser, addr:int, length:int =1):
    cmd = bytes([0xC1, addr, length])
    resp = send_cmd(ser, cmd)
    if resp.startswith(b'\xC1'):
        return resp
    elif resp == b'':
        print("No response")
        return None
    else:
        print("Unexpected Response", hexd(resp))
        return None

def dump_full_config(ser):
    print("Reading full configuration...")
    reg0 = read_register(ser, 0xF3)
    reg1 = read_register(ser, 0x04)
    channel = read_register(ser, 0x05)
    addh = read_register(ser, 0x00)
    addl = read_register(ser, 0x01)
    netid = read_register(ser, 0x02)
    print(hexd(reg0), hexd(reg1). hexd(channel), hexd(addh), hexd(addl), hexd(netid))


def main():
    if len(sys.argv) < 2:
        print("Usage: python e22_config_cli.py <serial_port>")
        sys.exit(1)

port = sys.argv[1]
ser = open_serial(port, 9600)
# resp = read_register(ser, 0x05)
# print(hexd(resp))
dump_full_config(ser)


if __name__ == '__main__':
    main()