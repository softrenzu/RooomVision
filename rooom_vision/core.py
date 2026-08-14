from __future__ import annotations

import hashlib
import json
from dataclasses import asdict, dataclass
from pathlib import Path

@dataclass(frozen=True, slots=True)
class Sample:
    path: str
    sha256: str
    bytes: int
    split: str
    labels: tuple[str,...]=()

class Dataset:
    def __init__(self,root:str|Path): self.root=Path(root).resolve(); self.samples=[]
    @staticmethod
    def split_for(digest:str)->str:
        n=int(digest[:8],16)%100
        return 'train' if n<80 else ('validation' if n<90 else 'test')
    def add(self,path:str|Path,labels:list[str]|None=None)->Sample:
        p=Path(path).resolve()
        if self.root not in p.parents and p!=self.root: raise ValueError('sample outside dataset root')
        raw=p.read_bytes(); digest=hashlib.sha256(raw).hexdigest()
        sample=Sample(str(p.relative_to(self.root)),digest,len(raw),self.split_for(digest),tuple(sorted(set(labels or []))))
        self.samples.append(sample); return sample
    def duplicates(self)->dict[str,list[str]]:
        groups={}
        for s in self.samples: groups.setdefault(s.sha256,[]).append(s.path)
        return {k:v for k,v in groups.items() if len(v)>1}
    def manifest(self)->str:
        return json.dumps([asdict(s) for s in sorted(self.samples,key=lambda x:x.path)],indent=2,sort_keys=True)
