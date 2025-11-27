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



class Tagihan_services:
    @staticmethod
    def create_tagihan(username, kwh_awal, InBulan , InTahun):

        id_pelanggan, id_daya = PelangganServices.get_id_pelanggan_id_daya(username)
        kwh_terakhir = PelangganServices.get_kwh_terakhir(username)
        tarif = TarifListrikServices.get_nominal_tarif(id_daya) or 0
        id_tarif = tarif['id_tarif']

        id_pajak = PelangganNonSubsidiServices.get_pajak(username) or 0
        id_diskon = PelangganSubsidiServices.get_diskon(username) or 0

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

        Tagihan.insert_data(id_pelanggan, id_tarif, kwh_awal, kwh_terakhir, tagihan, pajak, diskon, total_tagihan, bulan, tahun, status_tagihan)

    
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


# Tagihan_services.create_tagihan("yogaananda22", 1000 , 3 , 2034)