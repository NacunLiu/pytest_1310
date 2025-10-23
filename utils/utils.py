
        # response = client.read_holding_registers(address=address, count=2, slave=slave_id)
        # if response.isError():
        #     print(f"Error reading 32-bit register {address}")
        #     return None
        # raw = response.registers
import struct

from addr import BasicSettingAddr
from meter_info import get_meter_info

meter_info = get_meter_info()  # a dictionary that contains all meter and modbus connection info
slaveID = meter_info["meter_info"]["slave_id"]

def read_32bit(raw, data_type="float"):
    try:
        if data_type == "float":  # IEEE 754 Floating Point
            result = []
            for i in range(0, len(raw), 2):
                raw_bytes = struct.pack(">HH", raw[i], raw[i+1])  # Convert to bytes (Big-endian)
                result.append(struct.unpack(">f", raw_bytes)[0])  # Unpack as Float
            return result
        elif data_type == "acc32":  # 32-bit Integer (Accumulated)
            result = []
            for i in range(0, len(raw), 2):
                result.append((raw[i] << 16) | raw[i+1])
            return result
        elif data_type == "uint32":
            if len(raw) % 2 != 0:
                print("uint32 decoding requires an even number of registers.")
                return None
            result = []
            for i in range(0, len(raw), 2):
                value = (raw[i] << 16) | raw[i + 1]
                result.append(value)
            return result if len(result) > 1 else result[0]
        else:
            print(f"Unsupported data type: {data_type}")
            return None
    except Exception as e:
        print(f"Modbus error: {e}")
        return None


# async def read_register(address, count, client):
def read_register(address, count, client):
    # response = await client.read_holding_registers(address=address, count=count, slave=slaveID)
    response =client.read_holding_registers(address=address, count=count, slave=slaveID)
    if count == 1:
        return response.registers[0]
    else:
        return response.registers

# async def write_register(address, value, client):
#     await client.write_register(address=address, value=value[0], slave=slaveID)

def write_register(address, value, client):
    client.write_register(address=address, value=value[0], slave=slaveID)

