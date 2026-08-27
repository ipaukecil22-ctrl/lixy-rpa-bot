"""Deposit handler"""

from telethon import events
import logging
from utils.database import add_deposit_request
from utils.api import create_saweria_link

logger = logging.getLogger(__name__)

async def deposit_handler(event):
    """Handle /deposit command"""
    try:
        user_id = event.sender_id
        user = await event.client.get_entity(user_id)
        
        deposit_message = f"""
💰 **Deposit via Saweria**

Username: `{user.username or user.first_name}` (fixed)

📋 **Pilihan Deposit:**
• Minimal Rp 10.000
• Maksimal Rp 100.000.000

🔗 **Link Deposit:**
[Klik untuk deposit via Saweria](https://saweria.co/lixystore)

Atau masukkan jumlah deposit:
        """
        
        await event.reply(deposit_message, parse_mode='markdown', link_preview=False)
        
        # Store user state for next input
        logger.info(f'Deposit handler called by {user.first_name}')
        
    except Exception as e:
        logger.error(f'Error in deposit_handler: {e}')
        await event.reply('❌ Terjadi kesalahan. Silakan coba lagi.')
