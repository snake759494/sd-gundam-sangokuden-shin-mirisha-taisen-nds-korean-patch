import sys; sys.path.insert(0,'work')
import numpy as np, ctypes
from emu import *
def ram():
    """주 RAM 4MB를 빠르게 복사: savestate 대신 memory API 블록 읽기"""
    f=emu.lib.desmume_memory_read_long if hasattr(emu.lib,'desmume_memory_read_long') else None
    return np.array([f(a)&0xffffffff for a in range(0x2000000,0x2400000,4)],np.uint32)
