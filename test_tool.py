# Created and owned by Shoukhin.
import unittest
from tool import Lease,LeaseLab
class Tests(unittest.TestCase):
    def setUp(self):
        self.lab=LeaseLab()
    def test_exclusive(self):
        a=self.lab.acquire("a",5)
        self.assertIsNone(self.lab.acquire("b",5))
        self.assertTrue(self.lab.valid(a))
    def test_boundary(self):
        a=self.lab.acquire("a",5)
        self.lab.advance(5)
        self.assertFalse(self.lab.valid(a))
        self.assertFalse(self.lab.write(a,"old"))
    def test_takeover(self):
        a=self.lab.acquire("a",2)
        self.lab.advance(2)
        b=self.lab.acquire("b",2)
        self.assertGreater(b.epoch,a.epoch)
        self.assertFalse(self.lab.release(a))
        self.assertTrue(self.lab.write(b,"new"))
    def test_renew(self):
        a=self.lab.acquire("a",2)
        self.lab.advance(1)
        b=self.lab.renew(a,5)
        self.assertEqual(a.epoch,b.epoch)
        self.assertFalse(self.lab.valid(a))
        self.lab.advance(2)
        self.assertTrue(self.lab.valid(b))
    def test_renew_never_shortens(self):
        a=self.lab.acquire("a",10)
        self.assertEqual(self.lab.renew(a,1),a)
    def test_release_reacquire(self):
        a=self.lab.acquire("a",10)
        self.assertTrue(self.lab.release(a))
        b=self.lab.acquire("a",10)
        self.assertGreater(b.epoch,a.epoch)
        self.assertFalse(self.lab.write(a,"stale"))
    def test_expired_renew(self):
        a=self.lab.acquire("a",1)
        self.lab.advance(1)
        self.assertIsNone(self.lab.renew(a,10))
    def test_invalid(self):
        for ttl in (0,-1,True,1.5):
            with self.assertRaises(ValueError): self.lab.acquire("a",ttl)
        with self.assertRaises(ValueError): self.lab.acquire("",1)
        self.lab.advance(5)
        with self.assertRaises(ValueError): self.lab.advance(4)
    def test_wrong_owner(self):
        a=self.lab.acquire("a",5)
        self.assertFalse(self.lab.write(Lease("b",a.epoch,a.expires),"fake"))
        self.assertEqual(self.lab.records,[])
