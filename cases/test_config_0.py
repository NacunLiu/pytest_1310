import pymodbus
import pytest
import pytest_asyncio

from addr import BasicSettingAddr
from utils.setting_func import wiringConfiVoltage, writeCT1, writeCT2, writePT1, writePT2
from utils.utils import read_register

test_0_config = {
        "wiringConfiVoltage": 0,
        "writePT1": [0,2000],
        "writePT2": 2000,
        "writeCT1": 5,
        "writeCT2": 80,
    }

# @pytest_asyncio.fixture(scope='module')
# async def init_config(connect_async_client):
@pytest.fixture(scope='module')
def init_config(connect_client):
    # test_0_config = get_config() # TODO: config function & proper error handling

    # client = connect_async_client
    client = connect_client
    try:
        wiringConfiVoltage(test_0_config['wiringConfiVoltage'], client)
        writePT1(test_0_config['writePT1'], client)
        writePT2(test_0_config['writePT2'], client)
        writeCT1(test_0_config['writeCT1'], client)
        writeCT2(test_0_config['writeCT2'], client)    
        # await writePFType(test_0_config['writePFType'], client)
        # await wrtieEnegryType(test_0_config['wrtieEnegryType'], client)
        # await wrtieInType(test_0_config['wrtieInType'], client)

        # await realtimereadingType(test_0_config['realtimereadingType'], client)

        # await demandType(test_0_config['demandType'], client)
        # await demandWindow(test_0_config['demandWindow'], client)
        # await demandCalculateInterval(test_0_config['demandCalculateInterval'], client)


        base_dict = {
            'wiringConfiVoltage': read_register(BasicSettingAddr.WIRING_CONFIG_VOLTAGE, 1, client),    

            'writePT1': read_register(BasicSettingAddr.PT1_CONFIG, 2, client),
            'writePT2': read_register(BasicSettingAddr.PT2_CONFIG, 1, client),
            'writeCT1': read_register(BasicSettingAddr.CT1_CONFIG, 1, client),
            'writeCT2': read_register(BasicSettingAddr.CT2_CONFIG, 1, client),
            # 'writePFType': await read_register(BasicSettingAddr.PF_TYPE_ADDR, 1, client),
            # 'wrtieEnegryType': await read_register(BasicSettingAddr.ENERGY_TYPE_ADDR, 1, client),


            # 'realtimereadingType': await read_register(BasicSettingAddr.REALTIME_READING_TYPE_ADDR, 1, client),

            # 'energyFHType': await read_register(BasicSettingAddr.ENERGY_FH_TYPE_ADDR, 1, client),
            # 'demandType': await read_register(BasicSettingAddr.DEMAND_TYPE_ADDR, 1, client),
            # 'demandWindow': await read_register(BasicSettingAddr.DEMAND_WINDOW_ADDR, 1, client),
            # 'demandCalculateInterval': await read_register(BasicSettingAddr.DEMAND_CALC_INTERVAL_ADDR, 1, client),

        }

        parameter_dict = base_dict.copy()  

    # except pymodbus.exceptions.ConnectionException as e:
    #     print(f"error: {e}")
    #     raise e
    #     # pytest.skip(f"Failed to connect: {e}")
    except Exception as e:
        print(f"error: {e}")
        raise e
        # pytest.skip(f"Unexpected error: {e}")

    if not parameter_dict:
        pytest.skip("No data was collected from the meter")
        
    return parameter_dict

@pytest.mark.parametrize("setting, result", test_0_config.items() )
def test_config(init_config,setting,result,):
    assert init_config[setting] == result, f"Write {setting} as {result} failed, current:{init_config[setting]}"
