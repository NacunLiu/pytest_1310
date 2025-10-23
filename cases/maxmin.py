import pytest

from addr import RealTimeDataAddr
from reference import RealtimeData
from utils.utils import read_32bit


from dataclasses import dataclass
from datetime import datetime
import struct
from typing import Iterable, List, Optional


slave_id = 4

def test_reset_(connect_client):
    value = 0b1000000000000000
    
    try:
        reg = connect_client.write_registers(
            address=0x208,
            values=[value],
            slave=slave_id,
        )
        print(value)

    except Exception as e:
        raise e


def test_set_In_alarm(connect_client):
    
    try:
        reg = connect_client.write_registers(
            address=0x705,
            values=[29],
            slave=slave_id,
        )
        print(value)

    except Exception as e:
        raise e