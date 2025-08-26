import logging
from dataclasses import dataclass, field

from google.protobuf.message import Message

from logging_setup import log_protobuf_message
from proto.CommonMessages_External_pb2 import ProtoMessage, ProtoErrorRes
from proto.CommonModelMessages_External_pb2 import ProtoPayloadType
from proto.CSMessages_External_pb2 import ProtoManagerListRes
from proto.CSModelMessages_External_pb2 import ProtoCSPayloadType
from proto.mapping import MESSAGE_TYPE_TO_CLASS

logger = logging.getLogger(__name__)


@dataclass
class Cache:
    """Simple dataclass for storing cache"""
    managers: dict = field(default_factory=dict)


class MessageHandler:
    """
    Class for handling incoming messages

    Attributes:
        client: ProtoClient instance for callbacks
        mapping: dictionary linking payload types to the corresponding message classes
    """
    def __init__(self, client: 'ProtoClient'):
        self.client = client
        self.mapping = MESSAGE_TYPE_TO_CLASS
        self.cache: Cache = Cache()

    def handle(self, raw_message: bytes) -> None:
        """
        Handle incoming message depending on the payload type

        Args:
            raw_message: encoded protobuf message
        """
        raw_message: ProtoMessage = ProtoMessage.FromString(raw_message)

        if raw_message.payloadType in self.mapping:
            # Get the message class from ... according to the message type
            message_class: Message = self.mapping[raw_message.payloadType]
            # Create a Message instance from the raw message
            message: Message = message_class.FromString(raw_message.payload)
        else:
            logger.warning(f'The received message type {raw_message.payloadType} is not implemented')
            return

        logger.info(f'Received message {raw_message.payloadType} [{message.DESCRIPTOR.name}]')
        logger.debug(f'Full message: {log_protobuf_message(message)}')

        if raw_message.payloadType == ProtoPayloadType.ERROR_RES:
            message: ProtoErrorRes
            self._handle_error(message)
        elif raw_message.payloadType == ProtoCSPayloadType.PROTO_MANAGER_LIST_RES:
            message: ProtoManagerListRes
            self.cache.managers.update({m.managerId: m for m in message.manager})
            logger.info('Managers have been loaded')

    def _handle_error(self, message: ProtoErrorRes) -> None:
        logger.warning(log_protobuf_message(message))
        if message.errorCode == 'CANT_ROUTE_REQUEST':
            logger.info('Check the connection settings in config.py')
            self.client.close()
