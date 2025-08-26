import asyncio
import logging

from config import Config
from handler import MessageHandler
from message_factory import MessageFactory

logger = logging.getLogger(__name__)


class ProtoClient:
    """
    A client for connecting to Manager API proxy server, sending and receiving messages,
    and maintaining a heartbeat to keep the connection alive.

    Attributes:
        config: An instance of the Config class containing details for connection and authentication
        factory: An instance of the MessageFactory class for creating messages.
        handler: An instance of the MessageHandler class for handling incoming messages
        heartbeat_interval: Heartbeat interval in seconds
    """
    def __init__(self, config: Config):
        self.config: Config = config
        self.factory: MessageFactory = MessageFactory()
        self.handler: MessageHandler = MessageHandler(self)
        self.heartbeat_interval: int = 25

        self.__reader: asyncio.StreamReader | None = None
        self.__writer: asyncio.StreamWriter | None = None

        self.heartbeat_task: asyncio.Task = asyncio.create_task(self.__heartbeat_loop())
        self.receive_messages_task: asyncio.Task = asyncio.create_task(self.__receive_loop())

    async def __heartbeat_loop(self) -> None:
        """Internal method for sending periodic heartbeat messages to the server"""
        heartbeat_message = self.factory.get_heartbeat_message()
        try:
            while True:
                await asyncio.sleep(self.heartbeat_interval)
                logger.info('Sending heartbeat…')
                await self.send_message(heartbeat_message)
        except asyncio.CancelledError:
            logger.warning('Heartbeat task cancelled')

    async def __receive_loop(self) -> None:
        """Internal method for continuously receiving messages from the server"""
        try:
            while True:
                await asyncio.sleep(0.1)
                message = await self._receive_message()
                if message:
                    self.handler.handle(message)
        except asyncio.CancelledError:
            logger.warning('Receiving task cancelled')

    async def _authenticate(self) -> None:
        """Authenticate the client on the server by sending an authentication request"""
        auth_req = self.factory.get_auth_request(self.config)
        await self.send_message(auth_req)

    async def connect(self) -> None:
        """Connect to the proxy server and initiate the authentication process"""
        try:
            self.__reader, self.__writer = await asyncio.open_connection(
                host=self.config.proxy_host,
                port=self.config.proxy_port,
                ssl=True,
                server_hostname=self.config.proxy_host,
            )
        except Exception as e:
            logger.error(f'Error connecting: {e}')
            return self.close()
        logger.info('Connected')

        try:
            await self._authenticate()
        except Exception as e:
            logger.error(f'Error authenticating: {e}')
            self.close()

    async def send_message(self, message: bytes) -> None:
        """Send a message to the server.

        Args:
            message: The message to be sent.
        """
        if self.__writer:  # asyncio.StreamWriter
            length_prefix: bytes = len(message).to_bytes(length=4, byteorder='big')
            try:
                self.__writer.write(length_prefix + message)
                await self.__writer.drain()
            except Exception as e:
                logger.error(f'Error sending message: {e}')
                self.close()

    async def _receive_message(self) -> bytes | None:
        """Receive a message from the server.

       Returns:
           Union[None, bytes]: The received message, or None if an error occurs.
       """
        if self.__reader:
            length_prefix = await self.__reader.read(4)

            if length_prefix:
                message_length = int.from_bytes(length_prefix, byteorder='big')
                try:
                    return await self.__reader.readexactly(message_length)
                except Exception as e:
                    logger.error(f'Error receiving message: {e}')

    def close(self):
        """Close the client by cancelling background tasks and closing the connection"""
        self.heartbeat_task.cancel()
        self.receive_messages_task.cancel()

        if self.__writer:
            self.__writer.close()
