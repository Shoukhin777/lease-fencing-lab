# Created and owned by Shoukhin.
"""Deterministic lease-fencing model; no external execution."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Lease:
    owner: str
    epoch: int
    expires: int

class LeaseLab:
    def __init__(self):
        self.now=0
        self.epoch=0
        self.lease=None
        self.records=[]

    def advance(self,tick):
        if type(tick) is not int or tick<self.now:
            raise ValueError("clock must be a nondecreasing integer")
        self.now=tick

    @staticmethod
    def _duration(ttl):
        if type(ttl) is not int or ttl<=0:
            raise ValueError("ttl must be a positive integer")

    def active(self):
        return self.lease is not None and self.now<self.lease.expires

    def acquire(self,owner,ttl):
        self._duration(ttl)
        if not isinstance(owner,str) or not owner.strip():
            raise ValueError("nonempty owner required")
        if self.active():
            return None
        self.epoch+=1
        self.lease=Lease(owner,self.epoch,self.now+ttl)
        return self.lease

    def valid(self,lease):
        return isinstance(lease,Lease) and self.active() and lease==self.lease

    def renew(self,lease,ttl):
        self._duration(ttl)
        if not self.valid(lease):
            return None
        deadline=max(self.lease.expires,self.now+ttl)
        self.lease=Lease(lease.owner,lease.epoch,deadline)
        return self.lease

    def release(self,lease):
        if not self.valid(lease):
            return False
        self.lease=None
        return True

    def write(self,lease,payload):
        if not self.valid(lease):
            return False
        if not isinstance(payload,str):
            raise ValueError("payload must be text")
        self.records.append((lease.epoch,payload))
        return True

def demonstration():
    lab=LeaseLab()
    a=lab.acquire("node-a",5)
    assert lab.write(a,"first")
    lab.advance(5)
    b=lab.acquire("node-b",5)
    assert not lab.write(a,"stale")
    assert lab.write(b,"second")
    print("Synthetic failover: old epoch rejected; new epoch accepted.")

if __name__=="__main__":
    demonstration()
