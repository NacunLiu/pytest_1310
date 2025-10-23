import pytest

from addr import RealTimeDataAddr
from reference import RealtimeData
from utils.utils import read_32bit

expect_data = RealtimeData(5.0,5.0,5.0,5.0,120,120,120,120,207.7,207.7,207.7,207.7,60,1800,600,600,600,1800,600,600,600,0,0,0,0,1,1,1,1,0,120,240,0,120,240)  # TODO:fetch from function

@pytest.fixture(scope="module")
def realtime_data(connect_client):
    slave_id = 1
    try:
        reg = connect_client.read_holding_registers(address=RealTimeDataAddr.I_SYS, count=2* len(expect_data.__dict__), slave=slave_id)
        data = read_32bit(reg.registers,"float")

        return RealtimeData(*data)
    except Exception as e:
        raise e


@pytest.mark.parametrize("param, expect_result", expect_data.__dict__.items())
def test_realtime_data(realtime_data, param, expect_result):
    assert getattr(realtime_data, param) == pytest.approx(expect_result,abs=5)
