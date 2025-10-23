import time
import pytest

from addr import EnergyDataAddr
from meter_info import ENERGY_TIME_INTERVAL
from reference import EnergyData
from utils.utils import read_32bit

expect_data = EnergyData()  # TODO:fetch from function


@pytest.fixture(scope="module")
def energy_data(connect_client):
    slave_id = 5
    try:
        reg = connect_client.read_holding_registers(
            address=EnergyDataAddr.EP_EXP,
            count=2 * len(expect_data.__dict__),
            slave=slave_id,
        )
        data_start = read_32bit(
            reg.registers, "acc32"
        )  # TODO: check if data type is correct
        print(f"\n - Accumulating energy for {ENERGY_TIME_INTERVAL} seconds...")
        time.sleep(ENERGY_TIME_INTERVAL)
        end_reg = connect_client.read_holding_registers(
            address=EnergyDataAddr.EP_EXP,
            count=2 * len(expect_data.__dict__),
            slave=slave_id,
        )
        data_end = read_32bit(end_reg.registers, "acc32")

        data = [data_end[i] - data_start[i] for i in range(len(data_end))]
        return EnergyData(*data)

    except Exception as e:
        raise e


@pytest.mark.parametrize("param, expect_result", expect_data.__dict__.items())
def test_energy_data(energy_data, param, expect_result):
    assert getattr(energy_data, param) == pytest.approx(expect_result, abs=1)
