import sys, os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(BASE_DIR)

from models.Tagihan import Tagihan
from services.Pelanggan_non_subsidi_services import PelangganNonSubsidiServices
from services.Pelanggan_services import PelangganServices
from services.Pelanggan_subsidi_services import PelangganSubsidiServices
from services.Tarif_listrik_services import TarifListrikServices
from services.Pajak_services import PajakServices
from services.Diskon_services import DiskonServices as DiskonServices 
from app.database.connector import Database
import random



class Tagihan_services:
    @staticmethod
    def create_tagihan(username, InBulan , InTahun):

        id_pelanggan, id_daya = PelangganServices.get_id_pelanggan_id_daya(username)
        kwh_terakhir = PelangganServices.get_kwh_terakhir(username)
        tarif = TarifListrikServices.get_nominal_tarif(id_daya) or 0

        kwh_awal = Tagihan_services.create_kwh_terakhir_random(kwh_terakhir)

        id_pajak = PelangganNonSubsidiServices.get_pajak(username) or 0
        id_diskon = PelangganSubsidiServices.get_diskon(username) or 0

        # kwh_terakhir = Tagihan_services.create_kwh_terakhir_random(kwh_terakhir)

        nominal_pajak = PajakServices.get_nominal_pajak(id_pajak)
        if nominal_pajak is None:
            nominal_pajak = {"pajak": 0}

        nominal_diskon = DiskonServices.get_nominal_diskon(id_diskon)
        if nominal_diskon is None:
            nominal_diskon = {"diskon": 0}

        tagihan = Tagihan_services.hitungTotalTarif(kwh_terakhir, kwh_awal, tarif['hargaPerKwh'])
        pajak = PajakServices.hitung_pajak(tagihan, nominal_pajak['pajak']) or 0
        diskon = DiskonServices.hitung_diskon(tagihan, nominal_diskon['diskon']) or 0
        total_tagihan = Tagihan_services.hitungTotalTagihan(tagihan, pajak, diskon)

        bulan = InBulan
        tahun = InTahun
        status_tagihan = "belum bayar"

        Tagihan.insert_data(id_pelanggan, kwh_awal, kwh_terakhir, tagihan, pajak, diskon, total_tagihan, bulan, tahun, status_tagihan)
        Tagihan_services.updateKwhPraTagihan(id_pelanggan, kwh_awal)

    
    

    @staticmethod
    def generate_all_tagihan(bulan, tahun):
        dataUsername = Tagihan_services.get_username_pelanggan_for_create_tagihan()

        for row in dataUsername:
            username = row["username"]
            Tagihan_services.create_tagihan(username, bulan, tahun)

        print("SUCCESS: Semua tagihan berhasil digenerate!")

    @staticmethod
    def hitungKwh(kwh_awal, kwh_terakhir):
        return kwh_terakhir - kwh_awal
    
    @staticmethod
    def hitungTagihan(kwh, tarif):
        return kwh * tarif
    
    @staticmethod
    def hitungTotalTarif(kwh_awal, kwh_akhir , tarif ):
        Kwh = Tagihan_services.hitungKwh(kwh_awal, kwh_akhir)
        tagihan = Tagihan_services.hitungTagihan(Kwh, tarif)
        return tagihan
    
    @staticmethod
    def hitungTotalTagihan(tagihan, pajak, diskon):
        return tagihan + pajak - diskon


    @staticmethod
    def updateKwhPraTagihan(id_pelanggan, kwh_terakhir):
        try:
            cursor = Database.get_cursor()
            sql = """UPDATE pelanggan SET kwh_terakhir=%s WHERE id_pelanggan=%s"""
            val = (kwh_terakhir, id_pelanggan)
            cursor.execute(sql, val)
            Database.commit()
            return True
        except Exception as e:
            print("Error updating kwh_terakhir:", e)
            return False
        

    @staticmethod
    def create_kwh_terakhir_random(kwh_awal):
        random_angka = random.randint(50, 200)
        kwh_terakhir = kwh_awal + random_angka
        return kwh_terakhir

        
    @staticmethod
    def cek_kwh_terakhir(username):
        try:
            data = PelangganServices.find_pelanggan_by_username(username)

            # Jika return dictionary
            if isinstance(data, dict):
                return int(data.get("kwh_terakhir"))

            # Jika return object (ORM)
            if hasattr(data, "kwh_terakhir"):
                return int(data.kwh_terakhir)

            return None
        except Exception as e:
            print("Error checking kwh_terakhir:", e)
            return None
        
    @staticmethod
    def get_data_for_update(id_tagihan):
        try:
            cursor = Database.get_cursor()
            sql = """SELECT kwh_terakhir, bulan, tahun FROM tagihan WHERE id_tagihan=%s"""
            val = (id_tagihan, )
            cursor.execute(sql, val)
            Database.commit()
            result = cursor.fetchone()
            return result
        except Exception as e:
            print("Error select get_data_update:", e)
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
                    t.tagihan,
                    t.total_diskon,
                    t.total_pajak,
                    t.total_tagihan,
                    t.bulan,
                    t.tahun,
                    t.status_tagihan
                FROM tagihan t
                JOIN pelanggan p ON t.id_pelanggan = p.id_pelanggan
                JOIN users u ON p.id_user = u.id_users
                JOIN tarif_listrik tl ON p.id_daya = tl.id_daya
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
            
        
            
            # Execute query
            cursor.execute(query, tuple(params))
            
            # Get results - SUDAH DICTIONARY!
            results = cursor.fetchall()
            
            if results and len(results) > 0:
                pass
            
            # LANGSUNG RETURN, TIDAK PERLU KONVERSI LAGI!
            return results
            
        except Exception as e:
            print(f"\n  [ERROR] in get_all_tagihan: {e}")
            import traceback
            traceback.print_exc()
            # Return empty list jika error
            return []
    
    @staticmethod
    def delete_tagihan(id_tagihan):
        """Menghapus tagihan berdasarkan ID"""
        try:
            cursor = Database.get_cursor()
            query = "DELETE FROM tagihan WHERE id_tagihan = %s"
            cursor.execute(query, (id_tagihan,))
            Database.commit()
            return cursor.rowcount > 0
        except Exception as e:
            print(f"Error deleting tagihan: {e}")
            Database.rollback()
            return False
        
    @staticmethod
    def get_username_pelanggan_for_create_tagihan():
        try:
            cursor = Database.get_cursor()
            query = "SELECT username FROM users WHERE role = 'pelanggan'"
            cursor.execute(query)
            Database.commit()
            result = cursor.fetchall()
            return result
        except Exception as e:
            print("Error select get_username_pelanggan_for_create_tagihan:", e)
            return False

    @staticmethod
    def tagihan_verivikasi(bulan, tahun):
        try:
            cursor = Database.get_cursor()
            query = """
                SELECT id_tagihan FROM tagihan WHERE bulan = %s AND tahun = %s
            """
            val = (bulan, tahun)
            cursor.execute(query, val)
            Database.commit()
            result = cursor.fetchone()
            return result
        except Exception as e:
            print("Error select tagihan_verivikasi:", e)
            return None
        
    @staticmethod
    def tagihan_verivikasi_update(bulan, tahun, username):
        try:
            cursor = Database.get_cursor()
            query = """
                SELECT u.username, t.id_tagihan, t.tahun, t.bulan
                FROM tagihan t
                JOIN pelanggan p ON t.id_pelanggan = p.id_pelanggan
                JOIN users u ON p.id_user = u.id_users
                WHERE t.tahun = %s AND t.bulan = %s AND u.username = %s
            """
            val = (tahun, bulan, username)  # Perhatikan urutan, harus sama dengan placeholder
            cursor.execute(query, val)
            result = cursor.fetchone()
            return result
        except Exception as e:
            print("Error select tagihan_verifikasi_update:", e)
            return None

