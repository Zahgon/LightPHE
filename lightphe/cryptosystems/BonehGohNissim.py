# built-in dependencies
import random
import math
from typing import Optional, Tuple, Union

# third-party dependencies
from lightecc import LightECC
from lightecc.commons.errors import InvalidCurveOrder, PointNotOnCurve
from lightecc.interfaces.elliptic_curve import EllipticCurvePoint
from lightecc.commons.pairing import _fp2_pow, _fp2_mul
import sympy
from sympy.ntheory.residue_ntheory import sqrt_mod

# project dependencies
from lightphe.models.Homomorphic import Homomorphic
from lightphe.commons.logger import Logger

logger = Logger(module="lightphe/cryptosystems/BonehGohNissim.py")


class BonehGohNissim(Homomorphic):
    """
    Boneh-Goh-Nissim algorithm is homomorphic with respect to the addition.
        It's also somehow homomorphic with respect to the multiplication
        only for one multiplication per ciphertext.
    Ref: https://sefiks.com/2026/04/02/a-step-by-step-somewhat-homomorphic-encryption-example-with-boneh-goh-nissim-in-python/
    """

    REQUIRED_KEYS = {
        "public_key": ["curve", "G", "u", "h", "l"],
        "private_key": ["q1", "q2"],
        "nested": {"curve": ["a", "b", "p", "G", "n"]},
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
            key_size (int): size of the keys to generate in bits. Default is 1024.
        """
        self.keys = keys or self.generate_keys(
            key_size=key_size or 1024,
            max_tries=max_tries,
        )

        self.ec = LightECC(
            form_name="weierstrass",
            curve_name="custom",
            config={
                "a": self.keys["public_key"]["curve"]["a"],
                "b": self.keys["public_key"]["curve"]["b"],
                "p": self.keys["public_key"]["curve"]["p"],
                "G": self.keys["public_key"]["curve"]["G"],
                "n": self.keys["public_key"]["curve"]["n"],
            },
        )

        if "private_key" in self.keys and "q2" in self.keys["private_key"]:
            self.plaintext_modulo = self.keys["private_key"]["q2"]
        else:
            self.plaintext_modulo = self.keys["public_key"]["curve"]["n"]
        self.ciphertext_modulo = self.ec.modulo

    def generate_keys(
        self,
        key_size: int,
        max_tries: int = 10000,
    ):
        """
        Generate public and private keys of Boneh-Goh-Nissim cryptosystem
        Returns:
            keys (dict): having private_key and public_key keys
        """
        pass

    @staticmethod
    def __find_generator(p, max_tries=10000) -> Tuple[int, int]:
        pass

    def _has_private_key(self) -> bool:
        pass

    def generate_random_key(self) -> int:
        """
        Boneh-Goh-Nissim requires to generate one-time random key per encryption
        Returns:
            random key (int): one time random key for encryption
        """
        pass

    def encrypt(
        self, plaintext: int, random_key: Optional[int] = None
    ) -> EllipticCurvePoint:
        """
        Encrypt a given plaintext for optionally given random key with Boneh-Goh-Nissim
        Args:
            plaintext (int): message to encrypt
            random_key (int): one time random key for encryption
        Returns:
            ciphertext (EllipticCurvePoint): encrypted message as a point on the elliptic curve
        """
        pass

    def decrypt(self, ciphertext: Union[EllipticCurvePoint, Tuple[int, int]]) -> int:
        """
        Decrypt a given ciphertext with Boneh-Goh-Nissim.
        Handles both G1 ciphertexts (EllipticCurvePoint, from encryption/addition)
        and G_T ciphertexts (tuple in F_{p^2}, from homomorphic multiplication).

        Args:
            ciphertext: encrypted message — either an EllipticCurvePoint or
                a tuple (a, b) representing a + b*i in F_{p^2}
        Returns:
            plaintext (int): restored message
        """
        pass

    def _decrypt_gt(self, ciphertext: tuple, q1: int, q2: int) -> int:
        """
        Decrypt a G_T ciphertext (result of homomorphic multiplication).

        e(C1, C2)^q1 = e(G, G)^(q1 * m1 * m2)
        Solve DLP: find m such that base^m == target, where
            base = e(G, G)^q1
            target = e(C1, C2)^q1

        Args:
            ciphertext: pairing value (a, b) in F_{p^2}
            q1: private key component
        Returns:
            plaintext product m1 * m2
        """
        pass

    def add(
        self,
        ciphertext1: Union[EllipticCurvePoint, Tuple[int, int]],
        ciphertext2: Union[EllipticCurvePoint, Tuple[int, int]],
    ) -> Union[EllipticCurvePoint, Tuple[int, int]]:
        """
        Add two ciphertexts with Boneh-Goh-Nissim
        Args:
            ciphertext1 (EllipticCurvePoint): first encrypted message as a point on the elliptic curve
            ciphertext2 (EllipticCurvePoint): second encrypted message as a point on the elliptic curve
        Returns:
            result (tuple): resulting ciphertext after addition
        """
        pass

    def multiply(
        self,
        ciphertext1: EllipticCurvePoint,
        ciphertext2: EllipticCurvePoint,
    ) -> Tuple[int, int]:
        """
        Homomorphic multiplication of two ciphertexts using the bilinear pairing.
        The result is an element of F_{p^2} (the pairing target group G_T),
        not a point on the elliptic curve. BGN supports only one multiplication
        per ciphertext — the result cannot be multiplied again.

        Args:
            ciphertext1: first encrypted message (point on E(F_p))
            ciphertext2: second encrypted message (point on E(F_p))
        Returns:
            result (tuple): pairing value (a, b) representing a + b*i in F_{p^2}
        """
        pass

    def multiply_by_constant(
        self, ciphertext: Union[EllipticCurvePoint, Tuple[int, int]], constant: int
    ) -> Union[EllipticCurvePoint, Tuple[int, int]]:
        """
        Multiply a ciphertext by a constant with Boneh-Goh-Nissim
        Args:
            ciphertext (tuple): encrypted message as a tuple of two points on the elliptic curve
            constant (int): constant to multiply with the ciphertext
        Returns:
            result (tuple): resulting ciphertext after multiplication
        """
        pass

    def reencrypt(self, ciphertext: EllipticCurvePoint) -> EllipticCurvePoint:
        """
        Re-encrypt a given ciphertext with Boneh-Goh-Nissim
        Args:
            ciphertext (tuple): encrypted message as a tuple of two points on the elliptic curve
        Returns:
            reencrypted_ciphertext (tuple): re-encrypted message as a tuple of two points on the elliptic curve
        """
        pass
