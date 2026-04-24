# built-in dependencies
from typing import Union, Tuple, Optional
from decimal import Decimal, getcontext

# project dependencies
from lightphe.commons.logger import Logger

logger = Logger(module="lightphe/commons/phe_utils.py")

# pylint: disable=no-else-return, no-else-break


def normalize_input(value: Union[int, float], modulo: Union[int, str]) -> int:
    """
    Normaliz given value to be in the range of modulo
    Args:
        value (int, float): the value to be normalized
        modulo (int): the modulo value
    Returns:
        result (int, str): the normalized value
    """
    pass


def fractionize(
    value: float, modulo: int, precision: Optional[int] = None
) -> Tuple[int, int]:
    pass


def solve_dlp():
    # TODO: implement this later
    pass
