from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Optional as _Optional

DESCRIPTOR: _descriptor.FileDescriptor

class ProtoPayloadType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    PROTO_MESSAGE: _ClassVar[ProtoPayloadType]
    PROTO_SERVER_DEPTH_QUOTES_EVENT: _ClassVar[ProtoPayloadType]
    PROTO_SERVER_SPOT_EVENT: _ClassVar[ProtoPayloadType]
    PROTO_SERVER_DEPTH_EVENT: _ClassVar[ProtoPayloadType]
    PROTO_SERVER_TRAILING_SL_CHANGED_EVENT: _ClassVar[ProtoPayloadType]
    PROTO_SERVER_MARKET_DATA_EVENT: _ClassVar[ProtoPayloadType]
    ERROR_RES: _ClassVar[ProtoPayloadType]
    HEARTBEAT_EVENT: _ClassVar[ProtoPayloadType]
    PING_REQ: _ClassVar[ProtoPayloadType]
    PING_RES: _ClassVar[ProtoPayloadType]
    REGISTER_CSERVER_CONNECTION_REQ: _ClassVar[ProtoPayloadType]
    REGISTER_CSERVER_CONNECTION_RES: _ClassVar[ProtoPayloadType]
    UNREGISTER_CSERVER_CONNECTION_REQ: _ClassVar[ProtoPayloadType]
    UNREGISTER_CSERVER_CONNECTION_RES: _ClassVar[ProtoPayloadType]
    REGISTER_CID_CONNECTION_REQ: _ClassVar[ProtoPayloadType]
    REGISTER_CID_CONNECTION_RES: _ClassVar[ProtoPayloadType]
    UNREGISTER_CID_CONNECTION_REQ: _ClassVar[ProtoPayloadType]
    UNREGISTER_CID_CONNECTION_RES: _ClassVar[ProtoPayloadType]
    AVAILABLE_SERVICES_EVENT: _ClassVar[ProtoPayloadType]
    PROTO_UPV1_EVENT_SUBSCRIBE_REQ: _ClassVar[ProtoPayloadType]
    PROTO_UPV1_EVENT_SUBSCRIBE_RES: _ClassVar[ProtoPayloadType]

class ProtoErrorCode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    UNKNOWN_ERROR: _ClassVar[ProtoErrorCode]
    UNSUPPORTED_MESSAGE: _ClassVar[ProtoErrorCode]
    INVALID_REQUEST: _ClassVar[ProtoErrorCode]
    WRONG_PASSWORD: _ClassVar[ProtoErrorCode]
    TIMEOUT_ERROR: _ClassVar[ProtoErrorCode]
    ENTITY_NOT_FOUND: _ClassVar[ProtoErrorCode]
    CANT_ROUTE_REQUEST: _ClassVar[ProtoErrorCode]
    FRAME_TOO_LONG: _ClassVar[ProtoErrorCode]
    MARKET_CLOSED: _ClassVar[ProtoErrorCode]
    CONCURRENT_MODIFICATION: _ClassVar[ProtoErrorCode]
    BLOCKED_PAYLOAD_TYPE: _ClassVar[ProtoErrorCode]
    DATASTORE_IS_NOT_AVAILABLE: _ClassVar[ProtoErrorCode]
PROTO_MESSAGE: ProtoPayloadType
PROTO_SERVER_DEPTH_QUOTES_EVENT: ProtoPayloadType
PROTO_SERVER_SPOT_EVENT: ProtoPayloadType
PROTO_SERVER_DEPTH_EVENT: ProtoPayloadType
PROTO_SERVER_TRAILING_SL_CHANGED_EVENT: ProtoPayloadType
PROTO_SERVER_MARKET_DATA_EVENT: ProtoPayloadType
ERROR_RES: ProtoPayloadType
HEARTBEAT_EVENT: ProtoPayloadType
PING_REQ: ProtoPayloadType
PING_RES: ProtoPayloadType
REGISTER_CSERVER_CONNECTION_REQ: ProtoPayloadType
REGISTER_CSERVER_CONNECTION_RES: ProtoPayloadType
UNREGISTER_CSERVER_CONNECTION_REQ: ProtoPayloadType
UNREGISTER_CSERVER_CONNECTION_RES: ProtoPayloadType
REGISTER_CID_CONNECTION_REQ: ProtoPayloadType
REGISTER_CID_CONNECTION_RES: ProtoPayloadType
UNREGISTER_CID_CONNECTION_REQ: ProtoPayloadType
UNREGISTER_CID_CONNECTION_RES: ProtoPayloadType
AVAILABLE_SERVICES_EVENT: ProtoPayloadType
PROTO_UPV1_EVENT_SUBSCRIBE_REQ: ProtoPayloadType
PROTO_UPV1_EVENT_SUBSCRIBE_RES: ProtoPayloadType
UNKNOWN_ERROR: ProtoErrorCode
UNSUPPORTED_MESSAGE: ProtoErrorCode
INVALID_REQUEST: ProtoErrorCode
WRONG_PASSWORD: ProtoErrorCode
TIMEOUT_ERROR: ProtoErrorCode
ENTITY_NOT_FOUND: ProtoErrorCode
CANT_ROUTE_REQUEST: ProtoErrorCode
FRAME_TOO_LONG: ProtoErrorCode
MARKET_CLOSED: ProtoErrorCode
CONCURRENT_MODIFICATION: ProtoErrorCode
BLOCKED_PAYLOAD_TYPE: ProtoErrorCode
DATASTORE_IS_NOT_AVAILABLE: ProtoErrorCode

class ProtoIntRange(_message.Message):
    __slots__ = ("to",)
    FROM_FIELD_NUMBER: _ClassVar[int]
    TO_FIELD_NUMBER: _ClassVar[int]
    to: int
    def __init__(self, to: _Optional[int] = ..., **kwargs) -> None: ...

class ProtoLongRange(_message.Message):
    __slots__ = ("to",)
    FROM_FIELD_NUMBER: _ClassVar[int]
    TO_FIELD_NUMBER: _ClassVar[int]
    to: int
    def __init__(self, to: _Optional[int] = ..., **kwargs) -> None: ...

class ProtoDoubleRange(_message.Message):
    __slots__ = ("to",)
    FROM_FIELD_NUMBER: _ClassVar[int]
    TO_FIELD_NUMBER: _ClassVar[int]
    to: float
    def __init__(self, to: _Optional[float] = ..., **kwargs) -> None: ...

class ProtoGeoInfo(_message.Message):
    __slots__ = ("countryIsoCode", "cityName")
    COUNTRYISOCODE_FIELD_NUMBER: _ClassVar[int]
    CITYNAME_FIELD_NUMBER: _ClassVar[int]
    countryIsoCode: str
    cityName: str
    def __init__(self, countryIsoCode: _Optional[str] = ..., cityName: _Optional[str] = ...) -> None: ...
