import random
import math
from typing import Optional
import sympy
from lightphe.models.Homomorphic import Homomorphic
from lightphe.commons.logger import Logger

logger = Logger(module="lightphe/cryptosystems/OkamotoUchiyama.py")


class OkamotoUchiyama(Homomorphic):
    """
    Okamoto-Uchiyama algorithm is homomorphic with respect to the addition.
    Ref: https://sefiks.com/2023/10/20/a-step-by-step-partially-homomorphic-encryption-example-with-okamoto-uchiyama-in-python/
    """

    REQUIRED_KEYS = {
        "public_key": ["n", "g", "h"],
        "private_key": ["p", "q"],
    }

    def __init__(self, keys: Optional[dict] = None, key_size: Optional[int] = None):
        """
        Args:
            keys (dict): private - public key pair.
                set this to None if you want to generate random keys.
            key_size (int): key size in bits
        """
        self.keys = keys or self.generate_keys(key_size or 1024)
        self.plaintext_modulo = self.keys["public_key"]["n"]
        self.ciphertext_modulo = self.keys["public_key"]["n"]

    def generate_keys(self, key_size: int) -> dict:
        """
        Generate public and private keys of OkamotoUchiyama cryptosystem
        Args:
            key_size (int): key size in bits
        Returns:
            keys (dict): having private_key and public_key keys
        """
        pass

    def generate_random_key(self) -> int:
        """
        Okamoto-Uchiyama requires to generate one-time random key per encryption
        Returns:
            random key (int): one time random key for encryption
        """
        pass

    def encrypt(self, plaintext: int, random_key: Optional[int] = None) -> int:
        """
        Encrypt a given plaintext for optionally given random key with OkamotoUchiyama
        Args:
            plaintext (int): message to encrypt
            random_key (int): OkamotoUchiyama requires a random key
                Random key will be generated automatically if you do not set this.
        Returns:
            ciphertext (int): encrypted message
        """
        pass

    def decrypt(self, ciphertext: int):
        """
        Decrypt a given ciphertext with Okamoto-Uchiyama
        Args:
            ciphertext (int): encrypted message
        Returns:
            plaintext (int): restored message
        """
        pass

    def add(self, ciphertext1: int, ciphertext2: int) -> int:
        """
        Perform homomorphic addition on encrypted data.
        Result of this must be equal to E(m1 + m2)
        Encryption calculations are done in module n
        Args:
            ciphertext1 (int): 1st ciphertext created with OkamotoUchiyama
            ciphertext2 (int): 2nd ciphertext created with OkamotoUchiyama
        Returns:
            ciphertext3 (int): 3rd ciphertext created with OkamotoUchiyama
        """
        pass

    def multiply_by_constant(self, ciphertext: int, constant: int) -> int:
        """
        Multiply a ciphertext with a plain constant.
        Result of this must be equal to E(m1 * constant) where E(m1) = ciphertext
        Encryption calculations are done in module n squared.
        Args:
            ciphertext (int): ciphertext created with Okamoto-Uchiyama
            constant (int): known plain constant
        Returns:
            ciphertext (int): new ciphertext created with Okamoto-Uchiyama
        """
        pass

    def reencrypt(self, ciphertext: int) -> int:
        """
        Re-generate ciphertext with re-encryption. Many ciphertext will be decrypted to same plaintext.
        Args:
            ciphertext (int): given ciphertext
        Returns:
            new ciphertext (int): different ciphertext for same plaintext
        """
        pass

    def lx(self, x: int) -> int:
        """
        Find logarithm over cyclic group
        Args:
            x (int): some integer
        Returns:
            lx (int): (x-1) / p
        """
        pass
