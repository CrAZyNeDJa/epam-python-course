class Cipher:
    """Keyword cipher for the Latin alphabet."""

    ALPHABET = "abcdefghijklmnopqrstuvwxyz"

    def __init__(self, keyword):
        cipher_abc = ""
        for ch in keyword.lower() + self.ALPHABET:
            if ch in self.ALPHABET and ch not in cipher_abc:
                cipher_abc += ch
        plain = self.ALPHABET + self.ALPHABET.upper()
        secret = cipher_abc + cipher_abc.upper()
        self._encode_table = str.maketrans(plain, secret)
        self._decode_table = str.maketrans(secret, plain)

    def encode(self, data):
        """Encode the text with the keyword alphabet."""
        return data.translate(self._encode_table)

    def decode(self, data):
        """Decode the text back to the normal alphabet."""
        return data.translate(self._decode_table)