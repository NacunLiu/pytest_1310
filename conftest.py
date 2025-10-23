import pytest
from pymodbus.client import AsyncModbusSerialClient, ModbusSerialClient
import pytest_asyncio
from meter_info import get_meter_info

# this conftest is to build modbus connection with device and return a client for later to read/write modbus address
# it contains two functions, the first function is getting meter info and generate the client object from the ModbusSerialClient
# the second function is to use the client generated fromt the first one to start connection 

@pytest.fixture(scope="session")
def client():
    dev_info = get_meter_info()
    con_info = dev_info["connection_info"]
    
    # 返回的是一个ModbusSerialClient的对象
    return ModbusSerialClient(
        # method=dev_info["connection_type"], 
        port="COM" + str(con_info["port"]),
        baudrate=con_info["baudrate"], 
        stopbits=con_info["stopbits"],
        bytesize=con_info["bytesize"], 
        parity=con_info["parity"], 
        timeout=3, 
        retries=3
    ) 

@pytest.fixture(scope="module")
def connect_client(client): # client是上一个夹具的名字, pytest会直接使用上面的夹具client的返回值 client=ModbusSerialClient(...)
    try:
         client.connect()
         print("connect meter successful...")
    except Exception as e:
        print("xxxxxxxxxxxxx Failed to Connect to Device xxxxxxxxxxxxx")
        print(e)
        raise e
    yield client
    client.close()

# pytest_asyncio.fixture.default_fixture_loop_scope = "session"
# @pytest_asyncio.fixture(scope="session")
# async def async_client():

#     dev_info = get_meter_info()
#     con_info = dev_info["connection_info"]
#     return AsyncModbusSerialClient(
#         method=dev_info["connection_type"], 
#         port="COM" + str(con_info["port"]),
#         baudrate=con_info["baudrate"], 
#         stopbits=con_info["stopbits"],
#         bytesize=con_info["bytesize"], 
#         parity=con_info["parity"], 
#         timeout=3, 
#         retries=3
#     )


# @pytest_asyncio.fixture(scope="session")
# async def connect_async_client(async_client):
#     await async_client.connect()
#     if not async_client.connected:
#         raise RuntimeError("Modbus client failed to connect.")
    
#     yield async_client

#     await async_client.close()
