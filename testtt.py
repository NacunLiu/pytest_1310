from addr import RealTimeDataAddr
from reference import RealtimeData
from dataclasses import asdict
from pymodbus.client import AsyncModbusSerialClient, ModbusSerialClient
import pytest_asyncio
from meter_info import get_meter_info

dev_info = get_meter_info()
con_info = dev_info["connection_info"]
# client = ModbusSerialClient(
#     # method=dev_info["connection_type"], 
#     port="COM" + str(con_info["port"]),
#     baudrate=con_info["baudrate"], 
#     stopbits=con_info["stopbits"],
#     bytesize=con_info["bytesize"], 
#     parity=con_info["parity"], 
#     timeout=3, 
#     retries=3)

# client.connect()

from addr import RealTimeDataAddr
from reference import RealtimeData
from utils.utils import read_32bit

# expect_data = RealtimeData()  # TODO:fetch from function

# reg = client.read_holding_registers(address=RealTimeDataAddr.I_SYS, count=2* len(expect_data.__dict__), slave=1)
# data = read_32bit(reg.registers,"float")

# print(RealtimeData(*data).__dict__.items())
# alarm_reg = client.read_holding_registers(address=0x0700, count=48, slave=1)
# print("original: ",alarm_reg.registers)

# alarm_setting = [1, 511, 8, 0, 1000, 5, 0, 1100, 50, 6, 0, 1100, 100, 7, 0, 1100, 150, 4, 0, 1100, 500, 1, 0, 1040, 0, 2, 0, 1040, 0, 3, 0, 1040, 0, 0, 0, 1040, 0, 13, 0, 360, 0, 0, 0, 0, 0, 0, 0, 0]
# client.write_registers(address=0x0700,values=alarm_setting,slave=1)

# alarm_reg = client.read_holding_registers(address=0x0700, count=48, slave=1)
# print("after :", alarm_reg.registers)

from utils.data_models import AlarmSetting, SingleAlarmSetting


alarm_params_settings =  [5, 0, 1100, 50, 6, 0, 1100, 100, 7, 0, 1100, 150, 4, 0, 1100, 500, 1, 0, 1040, 0, 2, 0, 1040, 0, 3, 0, 1040, 0, 0, 0, 1040, 0, 13, 0, 360, 0, 0, 0, 0, 0, 0, 0, 0]
setting = AlarmSetting(ALARM_ENABLE=1, ALARM_CHANNEL=511, ALARM_CHANNEL_OUTPUT=8, ALARM_OUTPUT_MODE=0, PULSE_OUTPUT_TIME=1000)
setting.SETTING_LIST = []

result = []
for i in range(0, len(alarm_params_settings), 4):
    setting.SETTING_LIST.append(SingleAlarmSetting(*alarm_params_settings[i:i+4]))

setting_list = [ele for ele in setting.__dict__.values()]
for ele in setting.SETTING_LIST:
    result.append(ele.PARAM_NUMBER)
    result.append(ele.CONDITION)
    result.append(ele.THRESHOLD)
    result.append(ele.DELAY_TIME)
print(result)

