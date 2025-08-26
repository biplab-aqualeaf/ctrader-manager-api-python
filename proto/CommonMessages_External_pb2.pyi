import proto.CommonModelMessages_External_pb2 as _CommonModelMessages_External_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class ProtoMessage(_message.Message):
    __slots__ = ("payloadType", "payload", "clientMsgId")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    PAYLOAD_FIELD_NUMBER: _ClassVar[int]
    CLIENTMSGID_FIELD_NUMBER: _ClassVar[int]
    payloadType: int
    payload: bytes
    clientMsgId: str
    def __init__(self, payloadType: _Optional[int] = ..., payload: _Optional[bytes] = ..., clientMsgId: _Optional[str] = ...) -> None: ...

class ProtoErrorRes(_message.Message):
    __slots__ = ("payloadType", "errorCode", "description", "maintenanceEndTimestamp")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    ERRORCODE_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    MAINTENANCEENDTIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CommonModelMessages_External_pb2.ProtoPayloadType
    errorCode: str
    description: str
    maintenanceEndTimestamp: int
    def __init__(self, payloadType: _Optional[_Union[_CommonModelMessages_External_pb2.ProtoPayloadType, str]] = ..., errorCode: _Optional[str] = ..., description: _Optional[str] = ..., maintenanceEndTimestamp: _Optional[int] = ...) -> None: ...

class ProtoHeartbeatEvent(_message.Message):
    __slots__ = ("payloadType",)
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CommonModelMessages_External_pb2.ProtoPayloadType
    def __init__(self, payloadType: _Optional[_Union[_CommonModelMessages_External_pb2.ProtoPayloadType, str]] = ...) -> None: ...

class ProtoPingReq(_message.Message):
    __slots__ = ("payloadType", "timestamp")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    TIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CommonModelMessages_External_pb2.ProtoPayloadType
    timestamp: int
    def __init__(self, payloadType: _Optional[_Union[_CommonModelMessages_External_pb2.ProtoPayloadType, str]] = ..., timestamp: _Optional[int] = ...) -> None: ...

class ProtoPingRes(_message.Message):
    __slots__ = ("payloadType", "timestamp")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    TIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CommonModelMessages_External_pb2.ProtoPayloadType
    timestamp: int
    def __init__(self, payloadType: _Optional[_Union[_CommonModelMessages_External_pb2.ProtoPayloadType, str]] = ..., timestamp: _Optional[int] = ...) -> None: ...

class ProtoAvailableServicesEvent(_message.Message):
    __slots__ = ("payloadType", "socialAvailable", "copyAvailable", "datastoreAvailable", "blotterAvailable")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    SOCIALAVAILABLE_FIELD_NUMBER: _ClassVar[int]
    COPYAVAILABLE_FIELD_NUMBER: _ClassVar[int]
    DATASTOREAVAILABLE_FIELD_NUMBER: _ClassVar[int]
    BLOTTERAVAILABLE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CommonModelMessages_External_pb2.ProtoPayloadType
    socialAvailable: bool
    copyAvailable: bool
    datastoreAvailable: bool
    blotterAvailable: bool
    def __init__(self, payloadType: _Optional[_Union[_CommonModelMessages_External_pb2.ProtoPayloadType, str]] = ..., socialAvailable: bool = ..., copyAvailable: bool = ..., datastoreAvailable: bool = ..., blotterAvailable: bool = ...) -> None: ...

class ProtoUPv1EventSubscribeReq(_message.Message):
    __slots__ = ("payloadType", "subscriptionPayloadType")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    SUBSCRIPTIONPAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CommonModelMessages_External_pb2.ProtoPayloadType
    subscriptionPayloadType: _containers.RepeatedScalarFieldContainer[int]
    def __init__(self, payloadType: _Optional[_Union[_CommonModelMessages_External_pb2.ProtoPayloadType, str]] = ..., subscriptionPayloadType: _Optional[_Iterable[int]] = ...) -> None: ...

class ProtoUPv1EventSubscribeRes(_message.Message):
    __slots__ = ("payloadType",)
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CommonModelMessages_External_pb2.ProtoPayloadType
    def __init__(self, payloadType: _Optional[_Union[_CommonModelMessages_External_pb2.ProtoPayloadType, str]] = ...) -> None: ...
