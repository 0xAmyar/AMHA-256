import unittest
from amha256 import amha256

class AMHA256Tests(unittest.TestCase):

    def test_known_test_vectors(self):
        vectors = {
            "": "a1f6daa5df1958db23826b944edf5b257f382bca38235b41eaeda0f305d4b036",
            "hello": "8fe75c2a6abb8ad1366faeb40685f25ce89c13aad8ad0f0491a03ab8ffedab95",
            "AMHA-256": "84d0756636d47f663aa9a5fb74ab9b0fcdfdcce92bac87d95ef1129000350727",
            "GitHub": "23ffee3b72df68320d9c167b5c25b3532ea9abbcbf1676d853952c4bbdf51dca",
            "Hello World": "e9ccb848a1af00c4384a75b7cdb6953697018f5a06623096da1c5c8149c27c37",
        }

        for message, expected in vectors.items():
            with self.subTest(message=message):
                self.assertEqual(amha256(message), expected)

    def test_empty_input(self):
        self.assertEqual(len(amha256("")), 64)

    def test_long_input(self):
        self.assertEqual(len(amha256("A" * 10000)), 64)

    def test_whitespace(self):
        self.assertNotEqual(amha256("hello"), amha256("hello "))

    def test_unicode(self):
        self.assertNotEqual(amha256("سلام"), amha256("سلام!"))
        
    def test_digest_length(self):
        self.assertEqual(len(amha256("hello")), 64)

    def test_hex_output(self):
        digest = amha256("hello")
        self.assertTrue(all(c in "0123456789abcdef" for c in digest))

    def test_deterministic(self):
        self.assertEqual(amha256("AMHA"), amha256("AMHA"))

    def test_different_inputs(self):
        self.assertNotEqual(amha256("hello"), amha256("Hello"))

    def test_utf8(self):
        self.assertEqual(amha256("سلام"), amha256("سلام".encode("utf-8")))

    def test_bytes_and_bytearray(self):
        self.assertEqual(amha256(b"abc"), amha256(bytearray(b"abc")))

    def test_type_error(self):
        with self.assertRaises(TypeError):
            amha256(123)

if __name__ == "__main__":
    unittest.main()
