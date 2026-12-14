"""Konverter satuan: suhu dan panjang. python3 konverter.py c2f 100"""
import sys
def konversi(jenis,nilai):
    rumus={"c2f":lambda c:c*9/5+32,"f2c":lambda f:(f-32)*5/9,"km2mil":lambda k:k*0.621371,"mil2km":lambda m:m/0.621371,"kg2lb":lambda k:k*2.20462,"lb2kg":lambda l:l/2.20462}
    if jenis not in rumus: raise ValueError("Jenis: c2f f2c km2mil mil2km kg2lb lb2kg")
    return rumus[jenis](nilai)
if __name__=="__main__": print(konversi(sys.argv[1],float(sys.argv[2])))
