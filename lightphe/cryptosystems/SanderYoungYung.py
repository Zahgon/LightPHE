# built-in dependencies
import math
import random
from typing import Optional, List

# third-party dependencies
import sympy
from sympy import jacobi_symbol

# project dependencies
from lightphe.models.Homomorphic import Homomorphic
from lightphe.commons.logger import Logger


logger = Logger(module="lightphe/cryptosystems/SanderYoungYung.py")


class SanderYoungYung(Homomorphic):
    """
    Sander-Young-Yung algorithm is homomorphic with respect to bitwise AND.
        Ref: https://sefiks.com/2026/04/02/a-step-by-step-partially-homomorphic-sander-young-yung-example-in-python/
    """

    REQUIRED_KEYS = {
        "public_key": ["n", "x", "l"],
        "private_key": ["p", "q"],
    }

    def __init__(
        self,
        keys: Optional[dict] = None,
        key_size: Optional[int] = None,
        plaintext_limit: Optional[int] = None,
    ):
        """
        Args:
            keys (dict): private - public key pair.
                set this to None if you want to generate random keys.
            key_size (int): key size in bits
        """
        self.keys = keys or self.generate_keys(
            key_size or 1024, plaintext_limit=plaintext_limit
        )
        self.ciphertext_modulo = self.keys["public_key"]["n"]
        self.plaintext_modulo = self.keys["public_key"]["l"]

    def generate_keys(
        self,
        key_size: int,
        max_tries: int = 10000,
        plaintext_limit: Optional[int] = None,
    ) -> dict:
        """
        Generate public and private keys of Sander-Young-Yung cryptosystem
        Args:
            key_size (int): key size in bits
            max_tries (int): maximum number of attempts to find suitable keys

        Returns:
            keys (dict): having private_key and public_key keys
        """
        pass

    def generate_random_key(self) -> int:
        """
        Sander-Young-Yung requires to generate one-time random key per encryption
        Returns:
            random key (int): one time random key for encryption
        """
        pass

    def encrypt(self, plaintext: int) -> List[List[int]]:
        """
        Encrypt a given plaintext for optionally given random key with Sander-Young-Yung
        Args:
            plaintext (int): message to encrypt in binary format (0 or 1)
        Returns:
            ciphertexts (List[List[int]]): encrypted message as a list of lists of integers
        """
        pass

    def decrypt(self, ciphertext: List[List[int]]) -> int:
        """
        Decrypt a given ciphertext with Sander-Young-Yung
        Args:
            ciphertext (List[List[int]]): encrypted message as a list of lists of integers
        Returns:
            plaintext (int): restored message in binary format (0 or 1)
        """
        pass

    def homomorphic_and(
        self, ciphertext1: List[List[int]], ciphertext2: List[List[int]]
    ) -> List[List[int]]:
        pass

    def reencrypt(self, ciphertext: List[List[int]]) -> List[List[int]]:
        pass
