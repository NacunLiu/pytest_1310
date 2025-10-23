import pytest

from addr import AlarmSettingAddr
from utils.data_models import AlarmSetting, SingleAlarmSetting
from utils.utils import read_32bit


@pytest.fixture(scope="module")
def realtime_data(connect_client):
    slave_id = 1
    setting = AlarmSetting(ALARM_ENABLE=1, ALARM_CHANNEL=511, ALARM_CHANNEL_OUTPUT=8, ALARM_OUTPUT_MODE=0, PULSE_OUTPUT_TIME=1000)
    setting.SETTING_LIST = [
        SingleAlarmSetting(PARAM_NUMBER=5, CONDITION=0, THRESHOLD=1100, DELAY_TIME=500),
        SingleAlarmSetting(PARAM_NUMBER=6, CONDITION=0, THRESHOLD=1100, DELAY_TIME=1000),
        SingleAlarmSetting(PARAM_NUMBER=7, CONDITION=0, THRESHOLD=1100, DELAY_TIME=1500),
        SingleAlarmSetting(PARAM_NUMBER=4, CONDITION=0, THRESHOLD=1100, DELAY_TIME=2000),
        SingleAlarmSetting(PARAM_NUMBER=1, CONDITION=0, THRESHOLD=1040, DELAY_TIME=0),
        SingleAlarmSetting(PARAM_NUMBER=2, CONDITION=0, THRESHOLD=1040, DELAY_TIME=0),
        SingleAlarmSetting(PARAM_NUMBER=3, CONDITION=0, THRESHOLD=1040, DELAY_TIME=0),
        SingleAlarmSetting(PARAM_NUMBER=0, CONDITION=0, THRESHOLD=1040, DELAY_TIME=0),
        SingleAlarmSetting(PARAM_NUMBER=13, CONDITION=0, THRESHOLD=360, DELAY_TIME=0),
        # SingleAlarmSetting(PARAM_NUMBER=0, CONDITION=0, THRESHOLD=0, DELAY_TIME=0),
    ]
    try:

        # alarm_params_settings =  [5, 0, 1100, 50, 6, 0, 1100, 100, 7, 0, 1100, 150, 4, 0, 1100, 500, 1, 0, 1040, 0, 2, 0, 1040, 0, 3, 0, 1040, 0, 0, 0, 1040, 0, 13, 0, 360, 0, 0, 0, 0, 0, 0, 0, 0]

        setting_list = [ele for ele in setting.__dict__.values()]
        for ele in setting_list.SETTING_LIST:
            setting_list.append(ele.PARAM_NUMBER)
            setting_list.append(ele.CONDITION)
            setting_list.append(ele.THRESHOLD)
            setting_list.append(ele.DELAY_TIME)
        

        connect_client.write_registers(address=AlarmSettingAddr.ALARM_ENABLE, values=setting_list, slave=slave_id)
        reg = connect_client.read_holding_registers(address=AlarmSettingAddr.ALARM_ENABLE, count=5, slave=slave_id)
        

    except Exception as e:
        raise e


@pytest.mark.parametrize("param, expect_result", expect_data.__dict__.items())
def test_realtime_data(realtime_data, param, expect_result):
    assert getattr(realtime_data, param) == pytest.approx(expect_result,abs=5)
