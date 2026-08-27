"""Claim handler"""

from telethon import events
import logging
from utils.database import get_user_rewards, add_claim_request

logger = logging.getLogger(__name__)

async def claim_handler(event):
    """Handle /claim command"""
    try:
        user_id = event.sender_id
        
        claim_message = """
🎁 **Claim Reward**

📊 **Status Claim:**

**Input Claim:**
Jumlah: 1,5
Quantity: 3
Produk: Cookie Shopee, satu per baris

🎯 **Kontrol:**
[Simpan] [Laporan] [Reset]
[Start Claim] [Stop]
        """
        
        await event.reply(claim_message, parse_mode='markdown')
        logger.info(f'Claim handler called by user {user_id}')
        
    except Exception as e:
        logger.error(f'Error in claim_handler: {e}')
        await event.reply('❌ Terjadi kesalahan. Silakan coba lagi.')
