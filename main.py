"""CLI Python penghitung menit keterlambatan absensi dari jam masuk jadwal dan jam datang aktual."""
import argparse
def ke_menit(jam):
    h,m=jam.split(":"); return int(h)*60+int(m)
def terlambat(jadwal,datang):
    return max(0, ke_menit(datang)-ke_menit(jadwal))
def main():
    p=argparse.ArgumentParser(description="Hitung keterlambatan"); p.add_argument("jadwal"); p.add_argument("datang"); a=p.parse_args()
    t=terlambat(a.jadwal,a.datang); print(f"Terlambat: {t} menit" if t else "Tepat waktu")
if __name__=="__main__": main()
