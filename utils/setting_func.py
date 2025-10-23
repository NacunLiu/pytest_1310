from addr import BasicSettingAddr
from meter_info import get_meter_info


meter_info = get_meter_info()
slaveID = meter_info["meter_info"]["slave_id"]  # TODO: move slaveID to client (customized client class)

async def total_config(expect_config, client):
    await wiringConfiVoltage(expect_config[0], client)

    await writePT1(expect_config[2], client)
    await writePT2(expect_config[3], client)
    await writeCT1(expect_config[4], client)
    await writeCT2(expect_config[5], client)    

    await realtimereadingType(expect_config[12], client)

    # await energyFHType(expect_config[15], client)
    # await demandType(expect_config[16], client)
    # await demandWindow(expect_config[17], client)
    # await demandCalculateInterval(expect_config[18], client)    


async def wiringConfiVoltage(expect_Vconfig, client):
    """0 for 3LN, 1 for 2LL, 2 for 1LL, 3 for 1LN"""
    # await client.write_register(BasicSettingAddr.WIRING_CONFIG_VOLTAGE, expect_Vconfig, client)
    # await client.write_registers(address=BasicSettingAddr.WIRING_CONFIG_VOLTAGE, slave=slaveID, values=expect_Vconfig)
    client.write_registers(address=BasicSettingAddr.WIRING_CONFIG_VOLTAGE, slave=slaveID, values=expect_Vconfig)

async def writePT1 (expect_CT2config,client):
    await client.write_registers(address=BasicSettingAddr.PT1_CONFIG, count=2, slave=slaveID, values=expect_CT2config)
    
async def writePT2 (expect_CT2config,client):
    await client.write_registers(address=BasicSettingAddr.PT2_CONFIG, count=1, slave=slaveID, values=expect_CT2config)
    
async def writeCT1 (expect_CT1config,client):
    await client.write_registers(address=BasicSettingAddr.CT1_CONFIG, count=1, slave=slaveID, values=expect_CT1config)

async def writeCT2(expect_CT2config, client): 
    """ 1: 1A， 5：5A, 80: 80mA, 100: 100mA, 200:200mA, 333: 333mV, """
    await client.write_registers(address=BasicSettingAddr.CT2_CONFIG, count=1, slave=slaveID, values=expect_CT2config)

# async def writePFType(expect_PFconfig, client):
#     """IEC = 0/IEEE = 1"""
#     await client.write_registers(address=BasicSettingAddr.PF_TYPE_ADDR, slave=slaveID,values=expect_PFconfig)


# async def wrtieEnegryType(expect_energyType_config, client):
#     await client.write_registers(address=BasicSettingAddr.ENERGY_TYPE_ADDR, slave=slaveID,values=expect_energyType_config)  


    
async def wrtieIdirection(expect_IaDirec_config, client):
    """4 bits, order: A, B, C"""
    await client.write_registers(address=BasicSettingAddr.CURRENT_DIRECTION, slave=slaveID,values=expect_IaDirec_config)

    
async def realtimereadingType(expect_Tpye_config, client):
    """0: primary; 1: secondary"""
    await client.write_registers(address=BasicSettingAddr.READING_TYPE, slave=slaveID,values=expect_Tpye_config)



def _write_register_with_retry(client, address, expect_value, description, max_retries=5):
    """Helper function to handle register writing with retries"""
    client.connect()
    config_count = 0
    regsEtpr = client.read_holding_registers(address=address, count=1, slave=slaveID)
    print(f"original {description} is", regsEtpr.registers)
    
    while config_count < max_retries:
        client.write_registers(address=address, count=1, slave=slaveID, values=expect_value)
        time.sleep(2)
        regsEtpw = client.read_holding_registers(address=address, count=1, slave=slaveID)
        if regsEtpw.registers != expect_value:
            config_count += 1
            print(f"configuration failed for {description}", regsEtpw.registers)
        else:
            break
    
    print(f"new {description} is", regsEtpw.registers)
    print("write times", config_count)
    
    if config_count >= max_retries:
        client.close()
        return False
    else:
        time.sleep(2)
        client.close()
        return True