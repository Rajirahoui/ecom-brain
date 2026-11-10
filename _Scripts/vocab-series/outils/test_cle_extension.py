import base64
import unittest

import cle_extension as c


class IdExtension(unittest.TestCase):
    def test_id_is_first_32_hex_of_sha256_mapped_to_a_p(self):
        # sha256(b"") = e3b0c44298fc1c149afbf4c8996fb924...
        self.assertEqual(c.id_depuis_der(b""), "odlameecjipmbmbejkplpemijjgpljce")

    def test_id_from_base64_key_matches_der(self):
        self.assertEqual(c.id_depuis_cle(base64.b64encode(b"abc").decode()), c.id_depuis_der(b"abc"))

    def test_generated_key_gives_a_valid_id(self):
        cle, id_ = c.generer()
        self.assertEqual(id_, c.id_depuis_cle(cle))
        self.assertRegex(id_, r"^[a-p]{32}$")


if __name__ == "__main__":
    unittest.main()
