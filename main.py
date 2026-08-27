#!/usr/bin/env python3
"""
LixyRPA Bot - Telegram Bot untuk automation tasks
Main entry point
"""

import asyncio
import logging
from telethon import TelegramClient, events
from telethon.errors import SessionPasswordNeededError

from config import API_ID, API_HASH, PHONE_NUMBER, LOG_LEVEL, LOG_FILE
from handlers.start import start_handler
from handlers.deposit import deposit_handler
from handlers.claim import claim_handler
from handlers.token import token_handler
from utils.database import init_database
from utils.logger import setup_logger

# Setup logging
logger = setup_logger(__name__, LOG_LEVEL, LOG_FILE)

# Create client
client = TelegramClient('session_name', API_ID, API_HASH)

async def main():
    """Main bot function"""
    logger.info('Starting LixyRPA Bot...')
    
    # Initialize database
    try:
        init_database()
        logger.info('Database initialized successfully')
    except Exception as e:
        logger.error(f'Failed to initialize database: {e}')
        return
    
    # Start client
    try:
        await client.start(phone=PHONE_NUMBER)
        logger.info('Client started successfully')
    except SessionPasswordNeededError:
        logger.error('2FA password required. Please check your Telegram account.')
        return
    except Exception as e:
        logger.error(f'Failed to start client: {e}')
        return
    
    # Register handlers
    client.add_event_handler(start_handler, events.NewMessage(pattern='/start'))
    client.add_event_handler(deposit_handler, events.NewMessage(pattern='/deposit'))
    client.add_event_handler(claim_handler, events.NewMessage(pattern='/claim'))
    client.add_event_handler(token_handler, events.NewMessage(pattern='/token'))
    
    logger.info('Handlers registered')
    logger.info('Bot is running...')
    
    # Keep bot running
    await client.run_until_disconnected()

if __name__ == '__main__':
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.info('Bot stopped by user')
    except Exception as e:
        logger.error(f'Bot error: {e}')
