import sys, os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(BASE_DIR)

from app.database.connector import Database
from app.models.Tagihan import Tagihan


class Pembayaran:
    @staticmethod
    def bayar_tagihan(id_tagihan, metode_pembayaran):
        try:
            cursor = Database.get_cursor()
            
            # 1. Insert ke tabel pembayaran
            sql_insert = """
                INSERT INTO pembayaran (id_tagihan, metode_pembayaran, tanggal_pembayaran) 
                VALUES (%s, %s, NOW())
            """
            cursor.execute(sql_insert, (id_tagihan, metode_pembayaran))
            
            # 2. Update status di tabel tagihan jadi 'lunas'
            sql_update = """
                UPDATE tagihan 
                SET status_tagihan = 'lunas' 
                WHERE id_tagihan = %s
            """
            cursor.execute(sql_update, (id_tagihan,))
            
            Database.commit()
            return True
            
        except Exception as e:
            print("Error bayar tagihan:", e)
            return False
        
    @staticmethod
    def get_riwayat_pembayaran(id_pelanggan):
        try:
            cursor = Database.get_cursor()
            # Kita join ke tabel PEMBAYARAN (py) untuk ambil tanggal & metode
            sql = """
                SELECT 
                    t.id_tagihan,
                    CONCAT(d.daya, ' - ', d.jenis_daya, " / Rp. ", tl.hargaPerKwh) AS tarif,
                    t.kwh_awal,
                    t.kwh_terakhir,
                    t.total_tagihan,
                    t.bulan,
                    t.tahun,
                    t.status_tagihan,
                    py.tanggal_pembayaran,
                    py.metode_pembayaran
                FROM tagihan t
                JOIN pelanggan p ON t.id_pelanggan = p.id_pelanggan
                JOIN tarif_listrik tl ON p.id_daya = tl.id_daya
                JOIN daya d ON tl.id_daya = d.id_daya
                JOIN pembayaran py ON t.id_tagihan = py.id_tagihan
                WHERE 
                    t.id_pelanggan = %s 
                    AND t.status_tagihan = 'lunas'
                ORDER BY py.tanggal_pembayaran DESC
            """
            cursor.execute(sql, (id_pelanggan,))
            
            # Ubah hasil tuple ke dictionary agar Controller mudah membacanya
            results = cursor.fetchall()
            
            return results
            
        except Exception as e:
            print("Error fetching riwayat pembayaran:", e)
            return []
        
    
               
    @staticmethod
    def get_all_riwayat():
        try:
            cursor = Database.get_cursor()
            # Join ke tabel USERS untuk ambil nama pelanggan
            sql = """
                SELECT 
                    py.id_pembayaran,
                    u.nama AS nama_pelanggan,
                    t.bulan,
                    t.tahun,
                    t.total_tagihan,
                    py.tanggal_pembayaran,
                    py.metode_pembayaran
                FROM pembayaran py
                JOIN tagihan t ON py.id_tagihan = t.id_tagihan
                JOIN pelanggan p ON t.id_pelanggan = p.id_pelanggan
                JOIN users u ON p.id_user = u.id_users
                ORDER BY py.tanggal_pembayaran DESC
            """
            cursor.execute(sql)
            return cursor.fetchall()
            
        except Exception as e:
            print("Error fetching all riwayat admin:", e)
            return []
        
    @staticmethod
    def get_filtered_riwayat(keyword="", bulan=None, tahun=None):
        try:
            cursor = Database.get_cursor()
            query = """
                SELECT 
                    py.id_pembayaran,
                    u.nama AS nama_pelanggan,
                    t.bulan,
                    t.tahun,
                    t.total_tagihan,
                    py.tanggal_pembayaran,
                    py.metode_pembayaran
                FROM pembayaran py
                JOIN tagihan t ON py.id_tagihan = t.id_tagihan
                JOIN pelanggan p ON t.id_pelanggan = p.id_pelanggan
                JOIN users u ON p.id_user = u.id_users
                WHERE 1=1
            """
            
            params = []
            
            # Filter Keyword (Nama atau ID Pembayaran)
            if keyword:
                query += " AND (u.nama LIKE %s OR py.id_pembayaran LIKE %s)"
                params.append(f"%{keyword}%")
                params.append(f"%{keyword}%")
            
            # Filter Bulan
            if bulan and bulan != 0: # 0 berarti "Semua Bulan"
                query += " AND t.bulan = %s"
                params.append(bulan)
                
            # Filter Tahun
            if tahun:
                query += " AND t.tahun = %s"
                params.append(tahun)
                
            query += " ORDER BY py.tanggal_pembayaran DESC"
            
            cursor.execute(query, tuple(params))
            return cursor.fetchall()
            
        except Exception as e:
            print("Error fetching filtered riwayat:", e)
            return []