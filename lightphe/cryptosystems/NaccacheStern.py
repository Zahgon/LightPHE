import random
from typing import Optional
import math
import sympy
from sympy.ntheory.modular import solve_congruence
from tqdm import tqdm
from lightphe.models.Homomorphic import Homomorphic
from lightphe.commons.logger import Logger

logger = Logger(module="lightphe/cryptosystems/NaccacheStern.py")

# pylint: disable=simplifiable-if-expression, consider-using-enumerate, pointless-string-statement


class NaccacheStern(Homomorphic):
    """
    Naccache-Stern algorithm is homomorphic with respect to the addition.
    It is a generaliation of Benaloh cryptosystem
    Ref: https://sefiks.com/2023/10/26/a-step-by-step-partially-homomorphic-encryption-example-with-naccache-stern-in-python/
    Original paper: https://dl.acm.org/doi/pdf/10.1145/288090.288106
    """

    REQUIRED_KEYS = {
        "public_key": ["n", "g", "sigma"],
        "private_key": ["a", "b", "p", "q", "phi"],
    }

    def __init__(
        self,
        keys: Optional[dict] = None,
        key_size: Optional[int] = None,
        deterministic: bool = False,
        max_tries: int = 10000,
    ):
        """
        Args:
            keys (dict): private - public key pair.
                set this to None if you want to generate random keys.
            key_size (int): key size in bits. Less than many cryptosystems because
                decryption requires to solve DLP.
            deterministic (boolean): deterministic or probabilistic version of
                cryptosystem
            max_tries (int): maximum attempts to generate keys
        """
        # Naccache-Stern requires to solve DLP in decryption, so small key is recommended
        self.keys = keys or self.generate_keys(
            key_size=key_size or 1024, max_tries=max_tries
        )
        self.plaintext_modulo = self.keys["public_key"]["sigma"]
        self.ciphertext_modulo = self.keys["public_key"]["n"]
        self.deterministic = deterministic

    def generate_keys(self, key_size: int, max_tries: int = 10000) -> dict:
        """
        Generate public and private keys of Naccache-Stern cryptosystem
        Args:
            key_size (int): key size in bits (≥1024 recommended)
            max_tries (int): maximum attempts to generate keys
        Returns:
            keys (dict): containing 'private_key' and 'public_key'
        """
        pass

    def generate_random_key(self) -> int:
        """
        Naccache-Stern requires to generate one-time random key per encryption
        Returns:
            random key (int): one time random key for encryption
        """
        pass

    def encrypt(self, plaintext: int, random_key: Optional[int] = None) -> int:
        """
        Encrypt a given plaintext for optionally given random key with Naccache-Stern
        Args:
            plaintext (int): message to encrypt
            random_key (int): Naccache-Stern requires a random key
                Random key will be generated automatically if you do not set this.
        Returns:
            ciphertext (int): encrypted message
        """
        pass

    def decrypt(self, ciphertext: int):
        """
        Decrypt a given ciphertext with Naccache-Stern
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
            ciphertext1 (int): 1st ciphertext created with Naccache-Stern
            ciphertext2 (int): 2nd ciphertext created with Naccache-Stern
        Returns:
            ciphertext3 (int): 3rd ciphertext created with Naccache-Stern
        """
        pass

    def multiply_by_constant(self, ciphertext: int, constant: int) -> int:
        """
        Multiply a ciphertext with a plain constant.
        Result of this must be equal to E(m1 * constant) where E(m1) = ciphertext
        Encryption calculations are done in module n squared.
        Args:
            ciphertext (int): ciphertext created with Naccache-Stern
            constant (int): known plain constant
        Returns:
            ciphertext (int): new ciphertext created with Naccache-Stern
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
