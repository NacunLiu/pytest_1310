def get_meter_info():
    return {
        "connection_type": "rtu",
        "connection_info": {
            "port": 8,
            "baudrate": 19200,
            "stopbits": 1,
            "bytesize": 8,
            "parity": "N",
        },
        "meter_info": {
            "version": 2.22,
            "slave_id": 1,
        },
    }


ENERGY_TIME_INTERVAL = 60
