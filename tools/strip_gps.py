"""Remove GPS data from JPEG files, in place, without re-encoding the image.

    python3 tools/strip_gps.py path/to/photo.jpeg [more.jpeg ...]

Drops the GPSInfo pointer from the Exif IFD0 and zeroes the GPS directory and its values."""
import struct, sys
SIZES = {1:1,2:1,3:2,4:4,5:8,6:1,7:1,8:2,9:4,10:8,11:4,12:8}
def strip(path):
    d = bytearray(open(path, "rb").read())
    assert d[:2] == b"\xff\xd8", "not a jpeg"
    i = 2; changed = False; notes = []
    while i < len(d) - 4 and d[i] == 0xFF:
        m = d[i+1]
        if m == 0xDA: break
        ln = struct.unpack(">H", d[i+2:i+4])[0]
        seg = i + 4
        if m == 0xE1 and d[seg:seg+6] == b"Exif\0\0":
            t = seg + 6                      # TIFF header
            e = "<" if d[t:t+2] == b"II" else ">"
            ifd0 = t + struct.unpack(e+"I", d[t+4:t+8])[0]
            n = struct.unpack(e+"H", d[ifd0:ifd0+2])[0]
            for k in range(n):
                p = ifd0 + 2 + 12*k
                tag = struct.unpack(e+"H", d[p:p+2])[0]
                if tag == 0x8825:
                    g = t + struct.unpack(e+"I", d[p+8:p+12])[0]
                    gn = struct.unpack(e+"H", d[g:g+2])[0]
                    for j in range(gn):      # zero each GPS value stored outside the entry
                        q = g + 2 + 12*j
                        typ, cnt = struct.unpack(e+"HI", d[q+2:q+8])
                        sz = SIZES.get(typ, 1) * cnt
                        if sz > 4:
                            o = t + struct.unpack(e+"I", d[q+8:q+12])[0]
                            d[o:o+sz] = b"\0" * sz
                    d[g:g+2+12*gn+4] = b"\0" * (2+12*gn+4)
                    end = ifd0 + 2 + 12*n    # next-IFD pointer sits here
                    d[p:end+4-12] = d[p+12:end+4]
                    d[end+4-12:end+4] = b"\0" * 12
                    d[ifd0:ifd0+2] = struct.pack(e+"H", n-1)
                    changed = True
                    break
        elif m == 0xE1 and b"GPS" in d[seg:seg+ln-2]:
            notes.append("XMP mentions GPS")
        i += 2 + ln
    if changed: open(path, "wb").write(d)
    return changed, notes
for p in sys.argv[1:]:
    c, notes = strip(p)
    print(("stripped " if c else "no gps   ") + p, *notes)
