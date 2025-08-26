import logging
from typing import Union, Protocol, Callable

from config import Config
from logging_setup import log_protobuf_message

import proto.CSMessages_External_pb2 as CSMessages
from proto.CommonModelMessages_External_pb2 import ProtoPayloadType
from proto.CSModelMessages_External_pb2 import ProtoCSPayloadType
from proto.CommonMessages_External_pb2 import ProtoMessage, ProtoHeartbeatEvent

logger = logging.getLogger(__name__)


class MessageProtocol(Protocol):
    payloadType: Union[ProtoPayloadType, ProtoCSPayloadType]

    def SerializeToString(self) -> bytes:
        ...


class MessageFactory:
    """Generate messages of specific types"""
    @staticmethod
    def serialize(func: Callable[[...], MessageProtocol]) -> Callable[..., bytes]:
        """Decorator for serializing a protobuf message instance, wrapping it within the ProtoMessage structure"""
        def wrapper(*args, **kwargs) -> bytes:
            message = func(*args, **kwargs)
            logger.debug(f'Serializing message: {log_protobuf_message(message)}')

            payload_type = message.payloadType
            payload = message.SerializeToString()
            proto_message = ProtoMessage(payloadType=payload_type, payload=payload)
            return proto_message.SerializeToString()
        return wrapper

    @serialize
    def get_heartbeat_message(self):
        """ProtoHeartbeatEvent message"""
        return ProtoHeartbeatEvent()

    @serialize
    def get_auth_request(self, config: Config):
        """ProtoManagerAuthReq message"""
        return CSMessages.ProtoManagerAuthReq(
            plantId=config.plant,
            environmentName=config.env,
            login=config.login,
            passwordHash=config.password_hash
        )

    @serialize
    def manager_list_req(self):
        return CSMessages.ProtoManagerListReq()
