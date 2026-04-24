# built-in dependencies
import random
from typing import Optional, List
import math

# 3rd party dependencies
import sympy
from sympy import jacobi_symbol
from tqdm import tqdm

# project dependencies
from lightphe.models.Homomorphic import Homomorphic
from lightphe.commons.logger import Logger

logger = Logger(module="lightphe/cryptosystems/GoldwasserMicali.py")

# pylint:disable=consider-using-enumerate


class GoldwasserMicali(Homomorphic):
    """
    Goldwasser-Micali algorithm is homomorphic with respect to the Exclusively OR (XOR).
    Ref: sefiks.com/2023/10/27/a-step-by-step-partially-homomorphic-encryption-example-with-goldwasser-micali-in-python/
    """

    REQUIRED_KEYS = {
        "public_key": ["n", "x"],
        "private_key": ["p", "q"],
    }

    def __init__(
        self,
        keys: Optional[dict] = None,
        key_size: Optional[int] = None,
        max_tries: int = 10000,
    ):
        """
        Args:
            keys (dict): private - public key pair.
                set this to None if you want to generate random keys.
            key_size (int): key size in bits
            max_tries (int): maximum attempts to generate keys
        """

        self.keys = keys or self.generate_keys(
            key_size=key_size or 1024, max_tries=max_tries
        )
        self.ciphertext_modulo = self.keys["public_key"]["n"]

        # Plaintext can be any integer (even larger than n) because it is internally
        # encrypted bit by bit. Internally, each bit uses modulo 2, but LightPHE expects
        # integers, not bits. The original integer can be fully restored after decryption
        # even if it is larger than n.
        self.plaintext_modulo = self.keys["public_key"]["n"]

    def generate_keys(self, key_size: int, max_tries: int = 10000) -> dict:
        """
        Generate public and private keys of Goldwasser-Micali cryptosystem
        Args:
            key_size (int): key size in bits
            max_tries (int): maximum number of tries to generate keys
        Returns:
            keys (dict): having private_key and public_key keys
        """
        pass

    def generate_random_key(self) -> int:
        """
        Goldwasser-Micali requires to generate one-time random key that co-prime to n
        Returns:
            random key (int): one time random key for encryption
        """
        pass

    def encrypt(self, plaintext: int, random_key: Optional[int] = None) -> List[int]:
        """
        Encrypt a given plaintext for optionally given random key with Goldwasser-Micali
        Args:
            plaintext (int): message to encrypt
            random_key (int): Goldwasser-Micali requires a random key
                Random key will be generated automatically if you do not set this.
        Returns:
            ciphertext (int): encrypted message
        """
        pass

    def decrypt(self, ciphertext: List[int]) -> int:
        """
        Decrypt a given ciphertext with Goldwasser-Micali
        Args:
            ciphertext (int): encrypted message
        Returns:
            plaintext (int): restored message
        """
        pass

    def xor(self, ciphertext1: List[int], ciphertext2: List[int]) -> List[int]:
        """
        Perform homomorphic xor on encrypted data.
        Result of this must be equal to E(m1 ^ m2) = E(m1) ^ E(m2)
        Encryption calculations are done in module n
        Args:
            ciphertext1 (list of int): 1st ciphertext created with Goldwasser-Micali
            ciphertext2 (list of int): 2nd ciphertext created with Goldwasser-Micali
        Returns:
            ciphertext3 (list of int): 3rd ciphertext created with Goldwasser-Micali
        """
        pass

    def reencrypt(self, ciphertext: List[int]) -> List[int]:
        """
        Re-encrypt a given ciphertext with Goldwasser-Micali
        Args:
            ciphertext (int): encrypted message
        Returns:
            ciphertext (int): re-encrypted message
        """
        pass
