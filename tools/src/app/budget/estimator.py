"""Estimates the number of tokens. Pass your own TokenEstimator to BundleBuilder for exact numbers."""
import math
from abc import ABC, abstractmethod


class TokenEstimator(ABC):
    @abstractmethod
    def count(self, text: str) -> int:
        """The number of tokens in the text."""


class HeuristicEstimator(TokenEstimator):
    """No tokenizer, no dependencies. The ratios (characters per token) were fitted to real bundles
    with the o200k_base tokenizer; other models differ, so leave a margin."""
    PLAIN = 5.0                  # ASCII letters, digits and spaces
    PUNCTUATION = 2.5            # the rest of ASCII, mostly JSON syntax
    OTHER = 1.8                  # Cyrillic and everything else

    def count(self, text: str) -> int:
        other = sum(1 for c in text if ord(c) >= 128)
        plain = sum(1 for c in text if ord(c) < 128 and (c.isalnum() or c.isspace()))
        punctuation = len(text) - other - plain
        return math.ceil(plain / self.PLAIN + punctuation / self.PUNCTUATION + other / self.OTHER)
