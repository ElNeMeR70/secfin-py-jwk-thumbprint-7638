import unittest, core
class T(unittest.TestCase):
    def test_ok(self):
        self.assertEqual(len(core.jwk_thumbprint({'kty':'oct','k':'secret'})), 43)
if __name__=='__main__': unittest.main()
