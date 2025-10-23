from utils.data_models import AlarmLog, AlarmSetting, EnergyData, RealtimeData, SingleAlarmLog, SingleAlarmSetting
from dataclasses import dataclass
@dataclass(order=True)
class RealTimeDataAddr(RealtimeData):
    I_SYS:int = 0x2000
    I_A:int = 0x2002
    I_B:int = 0x2004
    I_C:int = 0x2006
    
    V_SYS:int = 0x2008
    V_A:int = 0x200A
    V_B:int = 0x200C
    V_C:int = 0x200E

    VL_SYS:int = 0x2010
    VL_AB:int = 0x2012
    VL_BC:int = 0x2014

    VL_CA:int = 0x2016

    FREQUENCY:int = 0x2018

@dataclass(order=True)
class EnergyDataAddr(EnergyData):
    EP_EXP:int = 0x2046 
    EP_A_EXP:int = 0x2048
    EP_B_EXP:int = 0x204A
    EP_C_EXP:int = 0x204C
    
    


class BasicSettingAddr:
    IMPULSE_CHOICE:int = 0x0203
    DEMAND_METHOD:int = 0x0204
    DEMAND_CAL_PERIOD:int = 0x0205
    DEMAND_CAL_SLIPPING_PERIOD:int = 0x0206

    P_CAL_METHOD:int = 0x0207

    READING_TYPE:int = 0x0210
    WIRING_CONFIG_VOLTAGE:int = 0x0211
    CT2_CONFIG:int = 0X0212
    CT1_CONFIG:int = 0x0213
    CTN:int = 0x0214
    PT2_CONFIG:int = 0x0215
    PT1_CONFIG:int = 0x0216 # 0x0216, 0x0217

    E_PULSE_CONSTANT:int = 0x0218
    E_PULSE_WIDTH:int = 0x0219
    E_PRECISION:int = 0x021A

    RELAY_OUTPUT_MODE:int = 0x021B

    WIRE_DETECTION:int = 0x021C
    CURRENT_DIRECTION:int = 0x021D  #4 bits, A, B, C

class AlarmLogsAddr(AlarmLog):
    log_1:SingleAlarmLog = SingleAlarmLog(HAPPENING_TIME=0x1700, ALARM_PARAM=0x1703, VALUE=0x1704, STATE=0x1705)
    # LOG2 ....

class AlarmSettingAddr(AlarmSetting):
    ALARM_ENABLE: int = 0x0700
    ALARM_CHANNEL: int = 0x0701
    ALARM_CHANNEL_OUTPUT: int = 0x0702
    ALARM_OUTPUT_MODE: int = 0x0703  # 1000ms
    PULSE_OUTPUT_TIME: int = 0x0704  # 1000ms
    # Only first setting is here
    SETTING_LIST: list[SingleAlarmSetting] = [SingleAlarmSetting(PARAM_NUMBER=0x0705, CONDITION=0x0706, THRESHOLD=0x0707, DELAY_TIME=0x0708)]

