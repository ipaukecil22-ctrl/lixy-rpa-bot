"""Start command handler"""

from telethon import events
import logging

logger = logging.getLogger(__name__)

async def start_handler(event):
    """Handle /start command"""
    try:
        user = await event.client.get_entity(event.sender_id)
        
        welcome_message = f"""
🤖 **Selamat datang di LixyRPA Bot**

Halo {user.first_name}! 👋

📋 **Menu Utama:**
/deposit - Deposit saldo
/claim - Klaim reward
/token - Token PLN
/checkout - Checkout produk
/config - Konfigurasi bot
/help - Bantuan

💡 Gunakan perintah di atas untuk memulai!
        """
        
        await event.reply(welcome_message, parse_mode='markdown')
        logger.info(f'Start handler called by {user.first_name}')
        
    except Exception as e:
        logger.error(f'Error in start_handler: {e}')
        await event.reply('❌ Terjadi kesalahan. Silakan coba lagi.')
