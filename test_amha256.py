import unittest
from amha256 import amha256

class AMHA256Tests(unittest.TestCase):

    
    def test_known_test_vectors(self):
        vectors = {
            "": "9b798687c8148825d391283bb6f93e91ef1f996574453265d0063cc1a2f23ceb",
            "hello": "85fe6262b38b9b9e417187bcfdc4cf8fe7d2a7faafede2461203f99ff546ffc0",
            "AMHA-256": "9c18e40e41ac65cc4683168ecaa35b3c73b5fcc6e7b232346c338f44005aaa16",
            "GitHub": "5a2071bc8812acad8bf84fc7a76c4ff3e7e16974062dcd3486ec3aedef25607d",
            "Hello World": "355cbaaf6ee5db1008eadec738b4e90a2090dbad4d7bd28df3c5317ba963e86b",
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
