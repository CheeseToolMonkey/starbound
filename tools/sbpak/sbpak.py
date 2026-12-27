"""Read-only reader for Starbound SBAsset6 .pak files."""
import json
import struct
import sys


def vlq(f):
    x = 0
    while True:
        b = f.read(1)[0]
        x = (x << 7) | (b & 0x7F)
        if not b & 0x80:
            return x


def rstr(f):
    return f.read(vlq(f)).decode("utf-8", "replace")


def value(f):
    t = f.read(1)[0]
    if t == 1:
        return None
    if t == 2:
        return struct.unpack(">d", f.read(8))[0]
    if t == 3:
        return f.read(1)[0] != 0
    if t == 4:
        v = vlq(f)
        return -(v >> 1) - 1 if v & 1 else v >> 1
    if t == 5:
        return rstr(f)
    if t == 6:
        return [value(f) for _ in range(vlq(f))]
    if t == 7:
        return {rstr(f): value(f) for _ in range(vlq(f))}
    raise ValueError(t)


class Pak:
    def __init__(self, path):
        self.f = open(path, "rb")
        assert self.f.read(8) == b"SBAsset6"
        (off,) = struct.unpack(">Q", self.f.read(8))
        self.f.seek(off)
        assert self.f.read(5) == b"INDEX"
        self.meta = {rstr(self.f): value(self.f) for _ in range(vlq(self.f))}
        self.files = {}
        for _ in range(vlq(self.f)):
            name = rstr(self.f)
            self.files[name] = struct.unpack(">QQ", self.f.read(16))

    def read(self, name):
        off, size = self.files[name]
        self.f.seek(off)
        return self.f.read(size)


if __name__ == "__main__":
    p = Pak(sys.argv[1])
    print(json.dumps(p.meta, ensure_ascii=False)[:600])
    print(len(p.files), "files")
