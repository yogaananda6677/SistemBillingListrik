import sys, os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(BASE_DIR)

from app.database.connector import Database
# from app.models.Pelanggan import Pelanggan
# from app.models.Tarif_listrik import TarifListrik


class Tagihan:
    @staticmethod
    def insert_data(id_pelanggan, kwh_awal, kwh_terakhir, tagihan, total_pajak, total_diskon, total_tagihan, bulan, tahun, status_tagihan):
        try:
            cursor = Database.get_cursor()
            sql = "INSERT INTO tagihan (id_pelanggan, kwh_awal, kwh_terakhir, tagihan,total_pajak, total_diskon, total_tagihan, bulan, tahun, status_tagihan) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)"
            val = (id_pelanggan, kwh_awal, kwh_terakhir, tagihan,total_pajak, total_diskon, total_tagihan, bulan, tahun, status_tagihan)
            cursor.execute(sql, val)
            Database.commit()
            return True
        except Exception as e:
            print("Error insert tagihan:", e)
            return None
        
    @staticmethod
    def update_data(id_tagihan, bulan, tahun):
        try:
            cursor = Database.get_cursor()
            sql = """
                UPDATE tagihan 
                SET bulan = %s, tahun = %s
                WHERE id_tagihan = %s
            """
            cursor.execute(sql, (bulan, tahun, id_tagihan))   
            Database.commit()

            return cursor.rowcount > 0  # True jika ada row yang ter-update
        except Exception as e:
            print("Error update tagihan:", e)
            return False
        
    @staticmethod
    def delete_data(id_tagihan):
        try:
            cursor = Database.get_cursor()
            sql = "DELETE FROM tagihan WHERE id_tagihan = %s"
            cursor.execute(sql, (id_tagihan,))    
            Database.commit()
            return cursor.rowcount > 0  # True jika sukses menghapus
        except Exception as e:
            print("Error delete pajak:", e)
            return False
        
    @staticmethod
    def select_all():
        try:
            cursor = Database.get_cursor()
            sql = "SELECT * FROM tagihan"
            cursor.execute(sql)
            return cursor.fetchall()
        except Exception as e:
            print("Error fetching all tagihan:", e)
            return None

    @staticmethod
    def get_all_tagihan(username="", status="", bulan="", tahun=""):
        """Mengambil semua data tagihan dengan filter"""
        try:
            cursor = Database.get_cursor()
            
            # Build query dinamis
            query = """
                SELECT 
                    t.id_tagihan,
                    u.username,
                    CONCAT(d.daya, ' - ', d.jenis_daya) AS tarif,
                    t.kwh_awal,
                    t.kwh_terakhir,
                    t.total_tagihan,
                    t.total_pajak,
                    t.bulan,
                    t.tahun,
                    t.status_tagihan
                FROM tagihan t
                JOIN pelanggan p ON t.id_pelanggan = p.id_pelanggan
                JOIN users u ON p.id_user = u.id_users
                JOIN tarif_listrik tl ON t.id_tarif = tl.id_tarif
                JOIN daya d ON tl.id_daya = d.id_daya
                WHERE 1=1
            """
            
            params = []
            
            # Tambahkan filter jika ada
            if username:
                query += " AND u.username LIKE %s"
                params.append(f"%{username}%")
            
            if status and status != "Pilih Status" and status != "":
                query += " AND t.status_tagihan = %s"
                params.append(status)
            
            if bulan and bulan != "Pilih Bulan" and bulan != "":
                query += " AND t.bulan = %s"
                params.append(bulan)
            
            if tahun and tahun != "Pilih Tahun" and tahun != "":
                query += " AND t.tahun = %s"
                params.append(tahun)
            
            query += " ORDER BY t.tahun DESC, t.bulan DESC"
            
            print(f"\n[TagihanModel] Executing query:")
            print(f"  Query: {query}")
            print(f"  Params: {params}")
            
            cursor.execute(query, tuple(params))
            
            # Debug: Lihat hasil query
            results = cursor.fetchall()
            print(f"  Raw results: {results}")
            print(f"  Number of rows: {len(results)}")
            
            if len(results) > 0:
                print(f"  First row raw: {results[0]}")
            
            # Get column names
            columns = [desc[0] for desc in cursor.description]
            print(f"  Columns: {columns}")
            
            # Convert to list of dicts
            data = []
            for row in results:
                row_dict = {}
                for i, col in enumerate(columns):
                    row_dict[col] = row[i]
                data.append(row_dict)
            
            print(f"  Converted data: {len(data)} rows")
            if data:
                print(f"  First converted row: {data[0]}")
            
            return data
            
        except Exception as e:
            print(f"Error in TagihanModel.get_all_tagihan: {e}")
            import traceback
            traceback.print_exc()
            return []
    
    @staticmethod
    def ViewtagihanPelanggan(id_pelanggan):
        try:
            cursor = Database.get_cursor()
            sql = """
                 SELECT 
                    t.id_tagihan,
                    CONCAT(d.daya, ' - ', d.jenis_daya, " / Rp. ", tl.hargaPerKwh) AS tarif,
                    t.kwh_awal,
                    t.kwh_terakhir,
                    t.total_tagihan,
                    t.total_pajak,
                    t.bulan,
                    t.tahun,
                    t.status_tagihan
                FROM tagihan t
                JOIN pelanggan p ON t.id_pelanggan = p.id_pelanggan
                JOIN daya d ON p.id_daya = d.id_daya          -- Ambil Daya milik Pelanggan
                JOIN tarif_listrik tl ON d.id_daya = tl.id_daya -- Ambil Tarif berdasarkan Daya tersebut
                WHERE 
                    t.id_pelanggan = %s AND
                    t.status_tagihan = 'belum bayar'
            """
            cursor.execute(sql, (id_pelanggan,))
            return cursor.fetchall()
        except Exception as e:

            print("Error fetching tagihan pelanggan:", e)
            return None
