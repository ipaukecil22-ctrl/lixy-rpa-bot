"""Token PLN handler"""

from telethon import events
import logging
from utils.database import get_user_tokens, add_token_request

logger = logging.getLogger(__name__)

async def token_handler(event):
    """Handle /token command"""
    try:
        user_id = event.sender_id
        
        token_message = """
⚡ **Token PLN 20.000**

🛒 **ANTREAN COOKIE SHOPEE**
Cookie Shopee, satu per baris

📋 **Daftar Token (Format: ID_PELANGGAN|QUANTITY):**
45145801283|3
87654321098|2
12345678901|5

📝 Keterangan: ID Pelanggan | Kanan: Quantity (berapa kali)

📊 **Status Batch:**
[Table dengan kolom: NOMOR PELANGGAN, QUANTITY AWAL, SELESAI, SISA, ]

Belum ada data
⚠️ Quantity otomatis berkurang setiap kali sukses — tidak perlu hapus riwayat

[Simpan] [Mulai] [Stop]
        """
        
        await event.reply(token_message, parse_mode='markdown')
        logger.info(f'Token handler called by user {user_id}')
        
    except Exception as e:
        logger.error(f'Error in token_handler: {e}')
        await event.reply('❌ Terjadi kesalahan. Silakan coba lagi.')
