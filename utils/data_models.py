from dataclasses import dataclass



@dataclass(order=True)
class RealtimeData:
    I_SYS: float = None
    I_A: float = None
    I_B: float = None
    I_C: float = None
    V_SYS: float = None
    V_A: float = None
    V_B: float = None
    V_C: float = None
    VL_SYS: float = None
    VL_AB: float = None
    VL_BC: float = None
    VL_CA: float = None
    FREQUENCY: float = None
    P_SYS: float = None
    P_A: float = None
    P_B: float = None
    P_C: float = None
    S_SYS: float = None
    S_A: float = None
    S_B: float = None
    S_C: float = None
    Q_SYS: float = None
    Q_A: float = None
    Q_B: float = None
    Q_C: float = None

    PF_SYS: float = None
    PF_A: float = None
    PF_B: float = None
    PF_C: float = None

    ANG_V_A: float = None
    ANG_V_B: float = None
    ANG_V_C: float = None

    ANG_I_A: float = None
    ANG_I_B: float = None
    ANG_I_C: float = None


@dataclass(order=True)
class EnergyData: 
    """ All data is 'Total' """
    EP_EXP: int = None
    EP_A_EXP: int = None
    EP_B_EXP: int = None
    EP_C_EXP: int = None

    EP_IMP: int = None
    EP_A_IMP: int = None
    EP_B_IMP: int = None
    EP_C_IMP: int = None

    ES_EXP: int = None
    ES_A_EXP: int = None
    ES_B_EXP: int = None
    ES_C_EXP: int = None

    ES_IMP: int = None
    ES_A_IMP: int = None 
    ES_B_IMP: int = None
    ES_C_IMP: int = None

    EQ_IMP_Q1: int = None
    EQ_A_IMP_Q1: int = None
    EQ_B_IMP_Q1: int = None
    EQ_C_IMP_Q1: int = None

    EQ_IMP_Q2: int = None
    EQ_A_IMP_Q2: int = None
    EQ_B_IMP_Q2: int = None
    EQ_C_IMP_Q2: int = None 

    EQ_IMP_Q3: int = None
    EQ_A_IMP_Q3: int = None
    EQ_B_IMP_Q3: int = None
    EQ_C_IMP_Q3: int = None 

    EQ_IMP_Q4: int = None
    EQ_A_IMP_Q4: int = None
    EQ_B_IMP_Q4: int = None
    EQ_C_IMP_Q4: int = None  


@dataclass(order=True)
class SingleAlarmSetting:
    PARAM_NUMBER:int = None
    CONDITION:int = None
    THRESHOLD:int = None
    DELAY_TIME:int = None

    
@dataclass(order=True)
class AlarmSetting:
    ALARM_ENABLE: int = None
    ALARM_CHANNEL: int = None
    ALARM_CHANNEL_OUTPUT: int = None
    ALARM_OUTPUT_MODE: int = None   # 1000ms
    PULSE_OUTPUT_TIME: int = None   # 1000ms

    SETTING_LIST: list[SingleAlarmSetting] = None



@dataclass(order=True)
class SingleAlarmLog:
    HAPPENING_TIME: int = None
    ALARM_PARAM: int = None
    VALUE: int = None
    STATE: int = None

@dataclass(order=True)
class AlarmLog:
    # 1ST
    log_1: SingleAlarmLog = None
    
