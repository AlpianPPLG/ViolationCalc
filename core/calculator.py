"""
Core calculation logic.
"""

def hitung_pelanggaran(indeks: float, persentase: float, max_point: int = 7000) -> float:
    """
    Menghitung poin pelanggaran berdasarkan rumus:
    indeks * max_point * persentase
    """
    return indeks * max_point * persentase
