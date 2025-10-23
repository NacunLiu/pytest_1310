import pytest

from addr import RealTimeDataAddr
from reference import RealtimeData
from utils.utils import read_32bit


from dataclasses import dataclass
from datetime import datetime
import struct
from typing import Iterable, List, Optional
from time import sleep

expect_data = RealtimeData()  # TODO:fetch from function

slave_id = 1
register_num=5


@dataclass
class GroupDecoded:
    index: int  # group index (0-based)
    raw_regs: List[int]  # the 5 raw registers
    value: float  # decoded float32
    timestamp: datetime  # decoded timestamp


def _regs_to_bytes(
    regs: Iterable[int],
    *,
    byte_swap_within_word: bool = False,
    word_swap: bool = False,
) -> bytes:
    """
    Convert 16-bit Modbus registers to a bytes sequence (big-endian per word by default),
    with optional byte-swap within each 16-bit word and word-order swap across words.
    """
    words = [int(r) & 0xFFFF for r in regs]
    if word_swap:
        words = list(reversed(words))

    b = bytearray()
    for w in words:
        hi_lo = w.to_bytes(2, byteorder="big", signed=False)  # [high, low]
        if byte_swap_within_word:
            hi_lo = bytes((hi_lo[1], hi_lo[0]))
        b.extend(hi_lo)
    return bytes(b)


def regs_to_float32(
    r0: int,
    r1: int,
    *,
    byte_swap_within_word: bool = False,
    word_swap: bool = False,
) -> float:
    """
    Combine two 16-bit registers into one IEEE-754 float32.
    By default expects ABCD order (big-endian words, big-endian bytes per word).
    Use swaps to match your device layout.
    """
    b = _regs_to_bytes(
        [r0, r1], byte_swap_within_word=byte_swap_within_word, word_swap=word_swap
    )
    # After assembling the byte order we want, unpack as big-endian float.
    return struct.unpack(">f", b)[0]


def decode_ts_bytes(
    six_bytes: bytes,
    *,
    base_year: int = 2000,
) -> datetime:
    """
    Decode 6 bytes interpreted as: YY MM DD HH MM SS (values are hex → decimal).
    Example: [0x19,0x07,0x10,0x0E,0x28,0x34] → 2025-07-16 14:40:52
    """
    if len(six_bytes) != 6:
        raise ValueError("Timestamp needs exactly 6 bytes.")
    yy, mo, dd, hh, mi, ss = (x for x in six_bytes)
    try:
        return datetime(base_year + yy, mo, dd, hh, mi, ss)
    except ValueError as e:
        return ("date: ",base_year + yy, mo, dd, hh, mi, ss)
        pass


def regs_to_timestamp(
    r2: int,
    r3: int,
    r4: int,
    *,
    byte_swap_within_word: bool = False,
    word_swap: bool = False,
    base_year: int = 2000,
) -> datetime:
    """
    Combine three 16-bit registers into 6 bytes and decode as YY MM DD HH MM SS.
    """
    b = _regs_to_bytes(
        [r2, r3, r4], byte_swap_within_word=byte_swap_within_word, word_swap=word_swap
    )
    return decode_ts_bytes(b, base_year=base_year)


def decode_groups_of_5(
    regs: List[int],
    *,
    float_byte_swap_within_word: bool = False,
    float_word_swap: bool = False,
    ts_byte_swap_within_word: bool = False,
    ts_word_swap: bool = False,
    base_year: int = 2000,
) -> List[GroupDecoded]:
    """
    Iterate a flat register list in groups of 5 and decode:
      - regs[i], regs[i+1]  -> float32
      - regs[i+2..i+4]      -> timestamp (YY MM DD HH MM SS)

    Swap knobs let you match device endianness without rewriting code.
    """
    if len(regs) % 5 != 0:
        raise ValueError(f"Register length {len(regs)} is not a multiple of 5.")

    out: List[GroupDecoded] = []
    for idx in range(0, len(regs), 5):
        group_index = idx // 5
        r0, r1, r2, r3, r4 = regs[idx : idx + 5]

        val = regs_to_float32(
            r0,
            r1,
            byte_swap_within_word=float_byte_swap_within_word,
            word_swap=float_word_swap,
        )
        ts = regs_to_timestamp(
            r2,
            r3,
            r4,
            byte_swap_within_word=ts_byte_swap_within_word,
            word_swap=ts_word_swap,
            base_year=base_year,
        )
        out.append(
            GroupDecoded(
                index=group_index,
                raw_regs=[r0, r1, r2, r3, r4],
                value=val,
                timestamp=ts,
            )
        )
    return out


# @pytest.mark.parametrize("param, expect_result", expect_data.__dict__.items())
def test_max_data(connect_client):
    # assert getattr(realtime_data, param) == pytest.approx(expect_result, abs=5)
    try:
        reg = connect_client.read_holding_registers(
            address=0x4000,
            count=register_num,
            slave=slave_id,
        )
        
        print("\n ============= max ===============")
        data = decode_groups_of_5(reg.registers)
        for param in data:
            print(param.value, param.timestamp)
            
        
    except Exception as e:
        print(e)


def test_min_data(connect_client):
    try:
        reg = connect_client.read_holding_registers(
            address=0x4100,
            count=register_num,
            slave=slave_id,
        )
        
        print("============= min ===============")
        data = decode_groups_of_5(reg.registers)
        for param in data:
            print(param.value, param.timestamp)
    except Exception as e:
        print(e)
