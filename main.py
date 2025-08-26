"""
Sample client for Spotware Manager's API

This is a demonstration application showcasing basic functionality.

DISCLAIMER: This application is provided as-is for demonstration purposes only. Its usage in production environments is
not supported, it does not represent an optimal solution, and there are no guarantees regarding its performance,
reliability, suitability for any specific purpose, or compatibility with future releases.

Modules:
    - client.py: Contains ProtoClient class managing the connection to the proxy server, sending and receiving messages.
    - config.py: Holds Config class used for getting settings for connection and authentication.
    - handler.py: Implements a handler for incoming messages.
    - logging_setup.py: Sets up logging configuration for the application.
    - message_factory.py: Provides a factory for generating messages.
    - proto/mapping.py: Defines mapping between message types and message classes.
    - main.py: Entry point for executing the application.
"""

import asyncio

from client import ProtoClient
from config import Config
from logging_setup import setup_logging


async def run_client(config: Config):
    proxy_client = ProtoClient(config)

    # Connect and authenticate on the proxy
    await proxy_client.connect()
    # Wait for authentication
    await asyncio.sleep(1)

    # Any additional actions should be performed here

    # Example of sending a request manager list for loading into proxy_client.handler.cache
    await proxy_client.send_message(proxy_client.factory.manager_list_req())

    # Endlessly receive new messages and maintain connection unless interrupted
    try:
        await asyncio.gather(
            proxy_client.receive_messages_task,
            proxy_client.heartbeat_task,
        )
    except asyncio.CancelledError:
        return


if __name__ == '__main__':
    setup_logging()

    try:
        asyncio.run(run_client(Config.static()))
    except KeyboardInterrupt:
        exit()
