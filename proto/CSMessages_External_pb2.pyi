import proto.CSModelMessages_External_pb2 as _CSModelMessages_External_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class ProtoHelloEvent(_message.Message):
    __slots__ = ("payloadType",)
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ...) -> None: ...

class ProtoManagerAuthReq(_message.Message):
    __slots__ = ("payloadType", "plantId", "environmentName", "login", "passwordHash")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    PLANTID_FIELD_NUMBER: _ClassVar[int]
    ENVIRONMENTNAME_FIELD_NUMBER: _ClassVar[int]
    LOGIN_FIELD_NUMBER: _ClassVar[int]
    PASSWORDHASH_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    plantId: str
    environmentName: str
    login: int
    passwordHash: str
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., plantId: _Optional[str] = ..., environmentName: _Optional[str] = ..., login: _Optional[int] = ..., passwordHash: _Optional[str] = ...) -> None: ...

class ProtoManagerAuthRes(_message.Message):
    __slots__ = ("payloadType", "permission")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    PERMISSION_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    permission: _containers.RepeatedScalarFieldContainer[_CSModelMessages_External_pb2.ProtoManagerPermission]
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., permission: _Optional[_Iterable[_Union[_CSModelMessages_External_pb2.ProtoManagerPermission, str]]] = ...) -> None: ...

class ProtoManagerGetAuthTokenReq(_message.Message):
    __slots__ = ("payloadType",)
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ...) -> None: ...

class ProtoManagerGetAuthTokenRes(_message.Message):
    __slots__ = ("payloadType", "token")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    TOKEN_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    token: str
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., token: _Optional[str] = ...) -> None: ...

class ProtoChangeTraderPasswordReq(_message.Message):
    __slots__ = ("payloadType", "traderId", "passwordHash")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    TRADERID_FIELD_NUMBER: _ClassVar[int]
    PASSWORDHASH_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    traderId: int
    passwordHash: str
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., traderId: _Optional[int] = ..., passwordHash: _Optional[str] = ...) -> None: ...

class ProtoChangeTraderPasswordRes(_message.Message):
    __slots__ = ("payloadType", "traderId")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    TRADERID_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    traderId: int
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., traderId: _Optional[int] = ...) -> None: ...

class ProtoCheckTraderPasswordReq(_message.Message):
    __slots__ = ("payloadType", "traderId", "passwordHash", "login")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    TRADERID_FIELD_NUMBER: _ClassVar[int]
    PASSWORDHASH_FIELD_NUMBER: _ClassVar[int]
    LOGIN_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    traderId: int
    passwordHash: str
    login: int
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., traderId: _Optional[int] = ..., passwordHash: _Optional[str] = ..., login: _Optional[int] = ...) -> None: ...

class ProtoCheckTraderPasswordRes(_message.Message):
    __slots__ = ("payloadType", "traderId")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    TRADERID_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    traderId: int
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., traderId: _Optional[int] = ...) -> None: ...

class ProtoChangeManagerPasswordReq(_message.Message):
    __slots__ = ("payloadType", "managerId", "passwordHash")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    MANAGERID_FIELD_NUMBER: _ClassVar[int]
    PASSWORDHASH_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    managerId: int
    passwordHash: str
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., managerId: _Optional[int] = ..., passwordHash: _Optional[str] = ...) -> None: ...

class ProtoChangeManagerPasswordRes(_message.Message):
    __slots__ = ("payloadType", "managerId")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    MANAGERID_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    managerId: int
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., managerId: _Optional[int] = ...) -> None: ...

class ProtoCheckManagerPasswordReq(_message.Message):
    __slots__ = ("payloadType", "managerId", "passwordHash")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    MANAGERID_FIELD_NUMBER: _ClassVar[int]
    PASSWORDHASH_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    managerId: int
    passwordHash: str
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., managerId: _Optional[int] = ..., passwordHash: _Optional[str] = ...) -> None: ...

class ProtoCheckManagerPasswordRes(_message.Message):
    __slots__ = ("payloadType", "managerId")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    MANAGERID_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    managerId: int
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., managerId: _Optional[int] = ...) -> None: ...

class ProtoExecutionEvent(_message.Message):
    __slots__ = ("payloadType", "executionType", "position", "order", "errorCode", "depositWithdraw", "deal", "eventId", "bonusDepositWithdraw", "isServerEvent", "depositToUsdRate", "notifyBigVolume")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    EXECUTIONTYPE_FIELD_NUMBER: _ClassVar[int]
    POSITION_FIELD_NUMBER: _ClassVar[int]
    ORDER_FIELD_NUMBER: _ClassVar[int]
    ERRORCODE_FIELD_NUMBER: _ClassVar[int]
    DEPOSITWITHDRAW_FIELD_NUMBER: _ClassVar[int]
    DEAL_FIELD_NUMBER: _ClassVar[int]
    EVENTID_FIELD_NUMBER: _ClassVar[int]
    BONUSDEPOSITWITHDRAW_FIELD_NUMBER: _ClassVar[int]
    ISSERVEREVENT_FIELD_NUMBER: _ClassVar[int]
    DEPOSITTOUSDRATE_FIELD_NUMBER: _ClassVar[int]
    NOTIFYBIGVOLUME_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    executionType: _CSModelMessages_External_pb2.ProtoExecutionType
    position: _CSModelMessages_External_pb2.ProtoPosition
    order: _CSModelMessages_External_pb2.ProtoOrder
    errorCode: str
    depositWithdraw: _CSModelMessages_External_pb2.ProtoDepositWithdraw
    deal: _CSModelMessages_External_pb2.ProtoDeal
    eventId: int
    bonusDepositWithdraw: _CSModelMessages_External_pb2.ProtoBonusDepositWithdraw
    isServerEvent: bool
    depositToUsdRate: float
    notifyBigVolume: bool
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., executionType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoExecutionType, str]] = ..., position: _Optional[_Union[_CSModelMessages_External_pb2.ProtoPosition, _Mapping]] = ..., order: _Optional[_Union[_CSModelMessages_External_pb2.ProtoOrder, _Mapping]] = ..., errorCode: _Optional[str] = ..., depositWithdraw: _Optional[_Union[_CSModelMessages_External_pb2.ProtoDepositWithdraw, _Mapping]] = ..., deal: _Optional[_Union[_CSModelMessages_External_pb2.ProtoDeal, _Mapping]] = ..., eventId: _Optional[int] = ..., bonusDepositWithdraw: _Optional[_Union[_CSModelMessages_External_pb2.ProtoBonusDepositWithdraw, _Mapping]] = ..., isServerEvent: bool = ..., depositToUsdRate: _Optional[float] = ..., notifyBigVolume: bool = ...) -> None: ...

class ProtoMarginChangedEvent(_message.Message):
    __slots__ = ("payloadType", "positionId", "usedMargin", "moneyDigits")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    POSITIONID_FIELD_NUMBER: _ClassVar[int]
    USEDMARGIN_FIELD_NUMBER: _ClassVar[int]
    MONEYDIGITS_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    positionId: int
    usedMargin: int
    moneyDigits: int
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., positionId: _Optional[int] = ..., usedMargin: _Optional[int] = ..., moneyDigits: _Optional[int] = ...) -> None: ...

class ProtoServerTimeReq(_message.Message):
    __slots__ = ("payloadType",)
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ...) -> None: ...

class ProtoServerTimeRes(_message.Message):
    __slots__ = ("payloadType", "timeInMillis")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    TIMEINMILLIS_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    timeInMillis: int
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., timeInMillis: _Optional[int] = ...) -> None: ...

class ProtoOrderDetailsReq(_message.Message):
    __slots__ = ("payloadType", "orderId")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    ORDERID_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    orderId: int
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., orderId: _Optional[int] = ...) -> None: ...

class ProtoOrderDetailsRes(_message.Message):
    __slots__ = ("payloadType", "orderSnapshot", "deal", "action")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    ORDERSNAPSHOT_FIELD_NUMBER: _ClassVar[int]
    DEAL_FIELD_NUMBER: _ClassVar[int]
    ACTION_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    orderSnapshot: _CSModelMessages_External_pb2.ProtoOrder
    deal: _containers.RepeatedCompositeFieldContainer[_CSModelMessages_External_pb2.ProtoDeal]
    action: _containers.RepeatedCompositeFieldContainer[_CSModelMessages_External_pb2.ProtoOrderAction]
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., orderSnapshot: _Optional[_Union[_CSModelMessages_External_pb2.ProtoOrder, _Mapping]] = ..., deal: _Optional[_Iterable[_Union[_CSModelMessages_External_pb2.ProtoDeal, _Mapping]]] = ..., action: _Optional[_Iterable[_Union[_CSModelMessages_External_pb2.ProtoOrderAction, _Mapping]]] = ...) -> None: ...

class ProtoRecalculateAccountMarginReq(_message.Message):
    __slots__ = ("payloadType", "traderID", "leverageInCents")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    TRADERID_FIELD_NUMBER: _ClassVar[int]
    LEVERAGEINCENTS_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    traderID: int
    leverageInCents: int
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., traderID: _Optional[int] = ..., leverageInCents: _Optional[int] = ...) -> None: ...

class ProtoRecalculateAccountMarginRes(_message.Message):
    __slots__ = ("payloadType",)
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ...) -> None: ...

class ProtoRecalculateSymbolMarginReq(_message.Message):
    __slots__ = ("payloadType", "groupId", "symbolId", "leverageId")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    GROUPID_FIELD_NUMBER: _ClassVar[int]
    SYMBOLID_FIELD_NUMBER: _ClassVar[int]
    LEVERAGEID_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    groupId: int
    symbolId: int
    leverageId: int
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., groupId: _Optional[int] = ..., symbolId: _Optional[int] = ..., leverageId: _Optional[int] = ...) -> None: ...

class ProtoRecalculateSymbolMarginRes(_message.Message):
    __slots__ = ("payloadType",)
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ...) -> None: ...

class ProtoRecalculateDynamicLeverageMarginReq(_message.Message):
    __slots__ = ("payloadType", "leverageId")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    LEVERAGEID_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    leverageId: int
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., leverageId: _Optional[int] = ...) -> None: ...

class ProtoRecalculateDynamicLeverageMarginRes(_message.Message):
    __slots__ = ("payloadType",)
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ...) -> None: ...

class ProtoLightGroupListReq(_message.Message):
    __slots__ = ("payloadType",)
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ...) -> None: ...

class ProtoLightGroupListRes(_message.Message):
    __slots__ = ("payloadType", "lightGroup")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    LIGHTGROUP_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    lightGroup: _containers.RepeatedCompositeFieldContainer[_CSModelMessages_External_pb2.ProtoLightGroup]
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., lightGroup: _Optional[_Iterable[_Union[_CSModelMessages_External_pb2.ProtoLightGroup, _Mapping]]] = ...) -> None: ...

class ProtoTraderListReq(_message.Message):
    __slots__ = ("payloadType", "fromTimestamp", "toTimestamp", "groupId", "hideIbParameters", "onlySubAccounts")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    FROMTIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    TOTIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    GROUPID_FIELD_NUMBER: _ClassVar[int]
    HIDEIBPARAMETERS_FIELD_NUMBER: _ClassVar[int]
    ONLYSUBACCOUNTS_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    fromTimestamp: int
    toTimestamp: int
    groupId: int
    hideIbParameters: bool
    onlySubAccounts: bool
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., fromTimestamp: _Optional[int] = ..., toTimestamp: _Optional[int] = ..., groupId: _Optional[int] = ..., hideIbParameters: bool = ..., onlySubAccounts: bool = ...) -> None: ...

class ProtoTraderListRes(_message.Message):
    __slots__ = ("payloadType", "trader", "hasMore")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    TRADER_FIELD_NUMBER: _ClassVar[int]
    HASMORE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    trader: _containers.RepeatedCompositeFieldContainer[_CSModelMessages_External_pb2.ProtoTrader]
    hasMore: bool
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., trader: _Optional[_Iterable[_Union[_CSModelMessages_External_pb2.ProtoTrader, _Mapping]]] = ..., hasMore: bool = ...) -> None: ...

class ProtoManagerSymbolListReq(_message.Message):
    __slots__ = ("payloadType",)
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ...) -> None: ...

class ProtoManagerSymbolListRes(_message.Message):
    __slots__ = ("payloadType", "symbol", "archivedSymbol")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    SYMBOL_FIELD_NUMBER: _ClassVar[int]
    ARCHIVEDSYMBOL_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    symbol: _containers.RepeatedCompositeFieldContainer[_CSModelMessages_External_pb2.ProtoManagerSymbol]
    archivedSymbol: _containers.RepeatedCompositeFieldContainer[_CSModelMessages_External_pb2.ProtoArchivedSymbol]
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., symbol: _Optional[_Iterable[_Union[_CSModelMessages_External_pb2.ProtoManagerSymbol, _Mapping]]] = ..., archivedSymbol: _Optional[_Iterable[_Union[_CSModelMessages_External_pb2.ProtoArchivedSymbol, _Mapping]]] = ...) -> None: ...

class ProtoManagerListReq(_message.Message):
    __slots__ = ("payloadType",)
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ...) -> None: ...

class ProtoManagerListRes(_message.Message):
    __slots__ = ("payloadType", "manager")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    MANAGER_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    manager: _containers.RepeatedCompositeFieldContainer[_CSModelMessages_External_pb2.ProtoManager]
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., manager: _Optional[_Iterable[_Union[_CSModelMessages_External_pb2.ProtoManager, _Mapping]]] = ...) -> None: ...

class ProtoPositionListReq(_message.Message):
    __slots__ = ("payloadType", "traderId", "fromTimestamp", "toTimestamp")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    TRADERID_FIELD_NUMBER: _ClassVar[int]
    FROMTIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    TOTIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    traderId: int
    fromTimestamp: int
    toTimestamp: int
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., traderId: _Optional[int] = ..., fromTimestamp: _Optional[int] = ..., toTimestamp: _Optional[int] = ...) -> None: ...

class ProtoPositionListRes(_message.Message):
    __slots__ = ("payloadType", "traderId", "position", "hasMore")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    TRADERID_FIELD_NUMBER: _ClassVar[int]
    POSITION_FIELD_NUMBER: _ClassVar[int]
    HASMORE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    traderId: int
    position: _containers.RepeatedCompositeFieldContainer[_CSModelMessages_External_pb2.ProtoPosition]
    hasMore: bool
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., traderId: _Optional[int] = ..., position: _Optional[_Iterable[_Union[_CSModelMessages_External_pb2.ProtoPosition, _Mapping]]] = ..., hasMore: bool = ...) -> None: ...

class ProtoPendingOrderListReq(_message.Message):
    __slots__ = ("payloadType", "traderId", "fromTimestamp", "toTimestamp")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    TRADERID_FIELD_NUMBER: _ClassVar[int]
    FROMTIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    TOTIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    traderId: int
    fromTimestamp: int
    toTimestamp: int
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., traderId: _Optional[int] = ..., fromTimestamp: _Optional[int] = ..., toTimestamp: _Optional[int] = ...) -> None: ...

class ProtoPendingOrderListRes(_message.Message):
    __slots__ = ("payloadType", "traderId", "order", "hasMore")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    TRADERID_FIELD_NUMBER: _ClassVar[int]
    ORDER_FIELD_NUMBER: _ClassVar[int]
    HASMORE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    traderId: int
    order: _containers.RepeatedCompositeFieldContainer[_CSModelMessages_External_pb2.ProtoOrder]
    hasMore: bool
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., traderId: _Optional[int] = ..., order: _Optional[_Iterable[_Union[_CSModelMessages_External_pb2.ProtoOrder, _Mapping]]] = ..., hasMore: bool = ...) -> None: ...

class ProtoBalanceHistoryListReq(_message.Message):
    __slots__ = ("payloadType", "traderId", "fromTimestamp", "toTimestamp")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    TRADERID_FIELD_NUMBER: _ClassVar[int]
    FROMTIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    TOTIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    traderId: int
    fromTimestamp: int
    toTimestamp: int
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., traderId: _Optional[int] = ..., fromTimestamp: _Optional[int] = ..., toTimestamp: _Optional[int] = ...) -> None: ...

class ProtoBalanceHistoryListRes(_message.Message):
    __slots__ = ("payloadType", "traderId", "depositWithdraw", "hasMore")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    TRADERID_FIELD_NUMBER: _ClassVar[int]
    DEPOSITWITHDRAW_FIELD_NUMBER: _ClassVar[int]
    HASMORE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    traderId: int
    depositWithdraw: _containers.RepeatedCompositeFieldContainer[_CSModelMessages_External_pb2.ProtoDepositWithdraw]
    hasMore: bool
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., traderId: _Optional[int] = ..., depositWithdraw: _Optional[_Iterable[_Union[_CSModelMessages_External_pb2.ProtoDepositWithdraw, _Mapping]]] = ..., hasMore: bool = ...) -> None: ...

class ProtoBonusHistoryListReq(_message.Message):
    __slots__ = ("payloadType", "traderId", "fromTimestamp", "toTimestamp")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    TRADERID_FIELD_NUMBER: _ClassVar[int]
    FROMTIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    TOTIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    traderId: int
    fromTimestamp: int
    toTimestamp: int
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., traderId: _Optional[int] = ..., fromTimestamp: _Optional[int] = ..., toTimestamp: _Optional[int] = ...) -> None: ...

class ProtoBonusHistoryListRes(_message.Message):
    __slots__ = ("payloadType", "traderId", "bonusDepositWithdraw", "hasMore")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    TRADERID_FIELD_NUMBER: _ClassVar[int]
    BONUSDEPOSITWITHDRAW_FIELD_NUMBER: _ClassVar[int]
    HASMORE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    traderId: int
    bonusDepositWithdraw: _containers.RepeatedCompositeFieldContainer[_CSModelMessages_External_pb2.ProtoBonusDepositWithdraw]
    hasMore: bool
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., traderId: _Optional[int] = ..., bonusDepositWithdraw: _Optional[_Iterable[_Union[_CSModelMessages_External_pb2.ProtoBonusDepositWithdraw, _Mapping]]] = ..., hasMore: bool = ...) -> None: ...

class ProtoExposureSymbolListReq(_message.Message):
    __slots__ = ("payloadType", "bookType")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    BOOKTYPE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    bookType: _CSModelMessages_External_pb2.ProtoBookRequestType
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., bookType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoBookRequestType, str]] = ...) -> None: ...

class ProtoExposureSymbolListRes(_message.Message):
    __slots__ = ("payloadType", "exposureSymbolRecord")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    EXPOSURESYMBOLRECORD_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    exposureSymbolRecord: _containers.RepeatedCompositeFieldContainer[_CSModelMessages_External_pb2.ProtoExposureSymbolRecord]
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., exposureSymbolRecord: _Optional[_Iterable[_Union[_CSModelMessages_External_pb2.ProtoExposureSymbolRecord, _Mapping]]] = ...) -> None: ...

class ProtoServerSettingsReq(_message.Message):
    __slots__ = ("payloadType",)
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ...) -> None: ...

class ProtoServerSettingsRes(_message.Message):
    __slots__ = ("payloadType", "serverSetting")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    SERVERSETTING_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    serverSetting: _containers.RepeatedCompositeFieldContainer[_CSModelMessages_External_pb2.ProtoServerSetting]
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., serverSetting: _Optional[_Iterable[_Union[_CSModelMessages_External_pb2.ProtoServerSetting, _Mapping]]] = ...) -> None: ...

class ProtoAssetListReq(_message.Message):
    __slots__ = ("payloadType",)
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ...) -> None: ...

class ProtoAssetListRes(_message.Message):
    __slots__ = ("payloadType", "asset")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    ASSET_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    asset: _containers.RepeatedCompositeFieldContainer[_CSModelMessages_External_pb2.ProtoAsset]
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., asset: _Optional[_Iterable[_Union[_CSModelMessages_External_pb2.ProtoAsset, _Mapping]]] = ...) -> None: ...

class ProtoPriceStreamListReq(_message.Message):
    __slots__ = ("payloadType",)
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ...) -> None: ...

class ProtoPriceStreamListRes(_message.Message):
    __slots__ = ("payloadType", "priceStream")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    PRICESTREAM_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    priceStream: _containers.RepeatedCompositeFieldContainer[_CSModelMessages_External_pb2.ProtoPriceStream]
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., priceStream: _Optional[_Iterable[_Union[_CSModelMessages_External_pb2.ProtoPriceStream, _Mapping]]] = ...) -> None: ...

class ProtoLiquidityFeedListReq(_message.Message):
    __slots__ = ("payloadType",)
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ...) -> None: ...

class ProtoLiquidityFeedListRes(_message.Message):
    __slots__ = ("payloadType", "feed")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    FEED_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    feed: _containers.RepeatedCompositeFieldContainer[_CSModelMessages_External_pb2.ProtoLiquidityFeed]
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., feed: _Optional[_Iterable[_Union[_CSModelMessages_External_pb2.ProtoLiquidityFeed, _Mapping]]] = ...) -> None: ...

class ProtoManagerDealListReq(_message.Message):
    __slots__ = ("payloadType", "traderId", "fromTimestamp", "toTimestamp", "maxRows", "closingDealsOnly", "includeAdditionalVolumes", "withFilledVolumeOnly", "groupId")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    TRADERID_FIELD_NUMBER: _ClassVar[int]
    FROMTIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    TOTIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    MAXROWS_FIELD_NUMBER: _ClassVar[int]
    CLOSINGDEALSONLY_FIELD_NUMBER: _ClassVar[int]
    INCLUDEADDITIONALVOLUMES_FIELD_NUMBER: _ClassVar[int]
    WITHFILLEDVOLUMEONLY_FIELD_NUMBER: _ClassVar[int]
    GROUPID_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    traderId: _containers.RepeatedScalarFieldContainer[int]
    fromTimestamp: int
    toTimestamp: int
    maxRows: int
    closingDealsOnly: bool
    includeAdditionalVolumes: bool
    withFilledVolumeOnly: bool
    groupId: _containers.RepeatedScalarFieldContainer[int]
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., traderId: _Optional[_Iterable[int]] = ..., fromTimestamp: _Optional[int] = ..., toTimestamp: _Optional[int] = ..., maxRows: _Optional[int] = ..., closingDealsOnly: bool = ..., includeAdditionalVolumes: bool = ..., withFilledVolumeOnly: bool = ..., groupId: _Optional[_Iterable[int]] = ...) -> None: ...

class ProtoManagerDealListRes(_message.Message):
    __slots__ = ("payloadType", "deal", "hasMore")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    DEAL_FIELD_NUMBER: _ClassVar[int]
    HASMORE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    deal: _containers.RepeatedCompositeFieldContainer[_CSModelMessages_External_pb2.ProtoDeal]
    hasMore: bool
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., deal: _Optional[_Iterable[_Union[_CSModelMessages_External_pb2.ProtoDeal, _Mapping]]] = ..., hasMore: bool = ...) -> None: ...

class ProtoManagerDealListByPositionIdReq(_message.Message):
    __slots__ = ("payloadType", "positionId", "fromTimestamp", "toTimestamp")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    POSITIONID_FIELD_NUMBER: _ClassVar[int]
    FROMTIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    TOTIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    positionId: int
    fromTimestamp: int
    toTimestamp: int
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., positionId: _Optional[int] = ..., fromTimestamp: _Optional[int] = ..., toTimestamp: _Optional[int] = ...) -> None: ...

class ProtoManagerDealListByPositionIdRes(_message.Message):
    __slots__ = ("payloadType", "deal", "hasMore")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    DEAL_FIELD_NUMBER: _ClassVar[int]
    HASMORE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    deal: _containers.RepeatedCompositeFieldContainer[_CSModelMessages_External_pb2.ProtoDeal]
    hasMore: bool
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., deal: _Optional[_Iterable[_Union[_CSModelMessages_External_pb2.ProtoDeal, _Mapping]]] = ..., hasMore: bool = ...) -> None: ...

class ProtoManagerOrderListByPositionIdReq(_message.Message):
    __slots__ = ("payloadType", "positionId", "fromTimestamp", "toTimestamp")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    POSITIONID_FIELD_NUMBER: _ClassVar[int]
    FROMTIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    TOTIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    positionId: int
    fromTimestamp: int
    toTimestamp: int
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., positionId: _Optional[int] = ..., fromTimestamp: _Optional[int] = ..., toTimestamp: _Optional[int] = ...) -> None: ...

class ProtoManagerOrderListByPositionIdRes(_message.Message):
    __slots__ = ("payloadType", "order", "hasMore")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    ORDER_FIELD_NUMBER: _ClassVar[int]
    HASMORE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    order: _containers.RepeatedCompositeFieldContainer[_CSModelMessages_External_pb2.ProtoOrder]
    hasMore: bool
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., order: _Optional[_Iterable[_Union[_CSModelMessages_External_pb2.ProtoOrder, _Mapping]]] = ..., hasMore: bool = ...) -> None: ...

class ProtoDynamicLeverageListReq(_message.Message):
    __slots__ = ("payloadType",)
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ...) -> None: ...

class ProtoDynamicLeverageListRes(_message.Message):
    __slots__ = ("payloadType", "leverage")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    LEVERAGE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    leverage: _containers.RepeatedCompositeFieldContainer[_CSModelMessages_External_pb2.ProtoDynamicLeverage]
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., leverage: _Optional[_Iterable[_Union[_CSModelMessages_External_pb2.ProtoDynamicLeverage, _Mapping]]] = ...) -> None: ...

class ProtoGSLScheduleListReq(_message.Message):
    __slots__ = ("payloadType",)
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ...) -> None: ...

class ProtoGSLScheduleListRes(_message.Message):
    __slots__ = ("payloadType", "schedule")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    SCHEDULE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    schedule: _containers.RepeatedCompositeFieldContainer[_CSModelMessages_External_pb2.ProtoGSLSchedule]
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., schedule: _Optional[_Iterable[_Union[_CSModelMessages_External_pb2.ProtoGSLSchedule, _Mapping]]] = ...) -> None: ...

class ProtoCrudTraderReq(_message.Message):
    __slots__ = ("payloadType", "operation", "trader", "validateVersion")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    OPERATION_FIELD_NUMBER: _ClassVar[int]
    TRADER_FIELD_NUMBER: _ClassVar[int]
    VALIDATEVERSION_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    operation: _CSModelMessages_External_pb2.ProtoCrudOperation
    trader: _CSModelMessages_External_pb2.ProtoTrader
    validateVersion: bool
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., operation: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCrudOperation, str]] = ..., trader: _Optional[_Union[_CSModelMessages_External_pb2.ProtoTrader, _Mapping]] = ..., validateVersion: bool = ...) -> None: ...

class ProtoCrudTraderRes(_message.Message):
    __slots__ = ("payloadType", "operation", "traderId")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    OPERATION_FIELD_NUMBER: _ClassVar[int]
    TRADERID_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    operation: _CSModelMessages_External_pb2.ProtoCrudOperation
    traderId: int
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., operation: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCrudOperation, str]] = ..., traderId: _Optional[int] = ...) -> None: ...

class ProtoCrudSymbolReq(_message.Message):
    __slots__ = ("payloadType", "operation", "symbol")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    OPERATION_FIELD_NUMBER: _ClassVar[int]
    SYMBOL_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    operation: _CSModelMessages_External_pb2.ProtoCrudOperation
    symbol: _CSModelMessages_External_pb2.ProtoManagerSymbol
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., operation: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCrudOperation, str]] = ..., symbol: _Optional[_Union[_CSModelMessages_External_pb2.ProtoManagerSymbol, _Mapping]] = ...) -> None: ...

class ProtoCrudSymbolRes(_message.Message):
    __slots__ = ("payloadType", "operation", "symbolId")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    OPERATION_FIELD_NUMBER: _ClassVar[int]
    SYMBOLID_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    operation: _CSModelMessages_External_pb2.ProtoCrudOperation
    symbolId: int
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., operation: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCrudOperation, str]] = ..., symbolId: _Optional[int] = ...) -> None: ...

class ProtoCrudGroupReq(_message.Message):
    __slots__ = ("payloadType", "operation", "group")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    OPERATION_FIELD_NUMBER: _ClassVar[int]
    GROUP_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    operation: _CSModelMessages_External_pb2.ProtoCrudOperation
    group: _CSModelMessages_External_pb2.ProtoGroup
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., operation: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCrudOperation, str]] = ..., group: _Optional[_Union[_CSModelMessages_External_pb2.ProtoGroup, _Mapping]] = ...) -> None: ...

class ProtoCrudGroupRes(_message.Message):
    __slots__ = ("payloadType", "operation", "groupId", "group")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    OPERATION_FIELD_NUMBER: _ClassVar[int]
    GROUPID_FIELD_NUMBER: _ClassVar[int]
    GROUP_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    operation: _CSModelMessages_External_pb2.ProtoCrudOperation
    groupId: int
    group: _CSModelMessages_External_pb2.ProtoGroup
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., operation: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCrudOperation, str]] = ..., groupId: _Optional[int] = ..., group: _Optional[_Union[_CSModelMessages_External_pb2.ProtoGroup, _Mapping]] = ...) -> None: ...

class ProtoCrudManagerReq(_message.Message):
    __slots__ = ("payloadType", "operation", "manager")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    OPERATION_FIELD_NUMBER: _ClassVar[int]
    MANAGER_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    operation: _CSModelMessages_External_pb2.ProtoCrudOperation
    manager: _CSModelMessages_External_pb2.ProtoManager
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., operation: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCrudOperation, str]] = ..., manager: _Optional[_Union[_CSModelMessages_External_pb2.ProtoManager, _Mapping]] = ...) -> None: ...

class ProtoCrudManagerRes(_message.Message):
    __slots__ = ("payloadType", "operation", "managerId")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    OPERATION_FIELD_NUMBER: _ClassVar[int]
    MANAGERID_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    operation: _CSModelMessages_External_pb2.ProtoCrudOperation
    managerId: int
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., operation: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCrudOperation, str]] = ..., managerId: _Optional[int] = ...) -> None: ...

class ProtoCrudAssetReq(_message.Message):
    __slots__ = ("payloadType", "operation", "asset")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    OPERATION_FIELD_NUMBER: _ClassVar[int]
    ASSET_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    operation: _CSModelMessages_External_pb2.ProtoCrudOperation
    asset: _CSModelMessages_External_pb2.ProtoAsset
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., operation: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCrudOperation, str]] = ..., asset: _Optional[_Union[_CSModelMessages_External_pb2.ProtoAsset, _Mapping]] = ...) -> None: ...

class ProtoCrudAssetRes(_message.Message):
    __slots__ = ("payloadType", "operation", "assetId")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    OPERATION_FIELD_NUMBER: _ClassVar[int]
    ASSETID_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    operation: _CSModelMessages_External_pb2.ProtoCrudOperation
    assetId: int
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., operation: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCrudOperation, str]] = ..., assetId: _Optional[int] = ...) -> None: ...

class ProtoCrudLiquidityFeedSymbolReq(_message.Message):
    __slots__ = ("payloadType", "operation", "liquidityFeedSymbol")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    OPERATION_FIELD_NUMBER: _ClassVar[int]
    LIQUIDITYFEEDSYMBOL_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    operation: _CSModelMessages_External_pb2.ProtoCrudOperation
    liquidityFeedSymbol: _CSModelMessages_External_pb2.ProtoLiquidityFeedSymbol
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., operation: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCrudOperation, str]] = ..., liquidityFeedSymbol: _Optional[_Union[_CSModelMessages_External_pb2.ProtoLiquidityFeedSymbol, _Mapping]] = ...) -> None: ...

class ProtoCrudLiquidityFeedSymbolRes(_message.Message):
    __slots__ = ("payloadType", "operation", "liquidityFeedSymbolId")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    OPERATION_FIELD_NUMBER: _ClassVar[int]
    LIQUIDITYFEEDSYMBOLID_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    operation: _CSModelMessages_External_pb2.ProtoCrudOperation
    liquidityFeedSymbolId: int
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., operation: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCrudOperation, str]] = ..., liquidityFeedSymbolId: _Optional[int] = ...) -> None: ...

class ProtoCrudSwapAndDividendProfileReq(_message.Message):
    __slots__ = ("payloadType", "operation", "swapAndDividendProfile")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    OPERATION_FIELD_NUMBER: _ClassVar[int]
    SWAPANDDIVIDENDPROFILE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    operation: _CSModelMessages_External_pb2.ProtoCrudOperation
    swapAndDividendProfile: _CSModelMessages_External_pb2.ProtoSwapAndDividendProfile
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., operation: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCrudOperation, str]] = ..., swapAndDividendProfile: _Optional[_Union[_CSModelMessages_External_pb2.ProtoSwapAndDividendProfile, _Mapping]] = ...) -> None: ...

class ProtoCrudSwapAndDividendProfileRes(_message.Message):
    __slots__ = ("payloadType", "operation", "swapAndDividendProfileId")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    OPERATION_FIELD_NUMBER: _ClassVar[int]
    SWAPANDDIVIDENDPROFILEID_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    operation: _CSModelMessages_External_pb2.ProtoCrudOperation
    swapAndDividendProfileId: int
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., operation: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCrudOperation, str]] = ..., swapAndDividendProfileId: _Optional[int] = ...) -> None: ...

class ProtoChangeBalanceReq(_message.Message):
    __slots__ = ("payloadType", "traderId", "amount", "comment", "type", "managerId", "externalNote", "source", "externalId", "newWay")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    TRADERID_FIELD_NUMBER: _ClassVar[int]
    AMOUNT_FIELD_NUMBER: _ClassVar[int]
    COMMENT_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    MANAGERID_FIELD_NUMBER: _ClassVar[int]
    EXTERNALNOTE_FIELD_NUMBER: _ClassVar[int]
    SOURCE_FIELD_NUMBER: _ClassVar[int]
    EXTERNALID_FIELD_NUMBER: _ClassVar[int]
    NEWWAY_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    traderId: int
    amount: int
    comment: str
    type: _CSModelMessages_External_pb2.ProtoChangeBalanceType
    managerId: int
    externalNote: str
    source: str
    externalId: str
    newWay: bool
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., traderId: _Optional[int] = ..., amount: _Optional[int] = ..., comment: _Optional[str] = ..., type: _Optional[_Union[_CSModelMessages_External_pb2.ProtoChangeBalanceType, str]] = ..., managerId: _Optional[int] = ..., externalNote: _Optional[str] = ..., source: _Optional[str] = ..., externalId: _Optional[str] = ..., newWay: bool = ...) -> None: ...

class ProtoChangeBalanceRes(_message.Message):
    __slots__ = ("payloadType", "traderId", "balanceHistoryId")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    TRADERID_FIELD_NUMBER: _ClassVar[int]
    BALANCEHISTORYID_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    traderId: int
    balanceHistoryId: int
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., traderId: _Optional[int] = ..., balanceHistoryId: _Optional[int] = ...) -> None: ...

class ProtoUpdateServerSettingsReq(_message.Message):
    __slots__ = ("payloadType", "serverSetting")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    SERVERSETTING_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    serverSetting: _containers.RepeatedCompositeFieldContainer[_CSModelMessages_External_pb2.ProtoServerSetting]
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., serverSetting: _Optional[_Iterable[_Union[_CSModelMessages_External_pb2.ProtoServerSetting, _Mapping]]] = ...) -> None: ...

class ProtoUpdateServerSettingsRes(_message.Message):
    __slots__ = ("payloadType",)
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ...) -> None: ...

class ProtoCreatePriceStreamReq(_message.Message):
    __slots__ = ("payloadType", "priceStream")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    PRICESTREAM_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    priceStream: _CSModelMessages_External_pb2.ProtoPriceStream
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., priceStream: _Optional[_Union[_CSModelMessages_External_pb2.ProtoPriceStream, _Mapping]] = ...) -> None: ...

class ProtoCreatePriceStreamRes(_message.Message):
    __slots__ = ("payloadType", "priceStreamId")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    PRICESTREAMID_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    priceStreamId: int
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., priceStreamId: _Optional[int] = ...) -> None: ...

class ProtoDeletePriceStreamReq(_message.Message):
    __slots__ = ("payloadType", "priceStreamId")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    PRICESTREAMID_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    priceStreamId: int
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., priceStreamId: _Optional[int] = ...) -> None: ...

class ProtoDeletePriceStreamRes(_message.Message):
    __slots__ = ("payloadType", "priceStreamId")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    PRICESTREAMID_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    priceStreamId: int
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., priceStreamId: _Optional[int] = ...) -> None: ...

class ProtoUpdatePriceStreamReq(_message.Message):
    __slots__ = ("payloadType", "priceStreamId", "name", "description", "updateSymbol")
    class ProtoUpdatePriceStreamSymbol(_message.Message):
        __slots__ = ("symbolId", "bidMarkup", "askMarkup", "operation", "markupIsRelative")
        SYMBOLID_FIELD_NUMBER: _ClassVar[int]
        BIDMARKUP_FIELD_NUMBER: _ClassVar[int]
        ASKMARKUP_FIELD_NUMBER: _ClassVar[int]
        OPERATION_FIELD_NUMBER: _ClassVar[int]
        MARKUPISRELATIVE_FIELD_NUMBER: _ClassVar[int]
        symbolId: int
        bidMarkup: int
        askMarkup: int
        operation: _CSModelMessages_External_pb2.ProtoCrudOperation
        markupIsRelative: bool
        def __init__(self, symbolId: _Optional[int] = ..., bidMarkup: _Optional[int] = ..., askMarkup: _Optional[int] = ..., operation: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCrudOperation, str]] = ..., markupIsRelative: bool = ...) -> None: ...
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    PRICESTREAMID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    UPDATESYMBOL_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    priceStreamId: int
    name: str
    description: str
    updateSymbol: _containers.RepeatedCompositeFieldContainer[ProtoUpdatePriceStreamReq.ProtoUpdatePriceStreamSymbol]
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., priceStreamId: _Optional[int] = ..., name: _Optional[str] = ..., description: _Optional[str] = ..., updateSymbol: _Optional[_Iterable[_Union[ProtoUpdatePriceStreamReq.ProtoUpdatePriceStreamSymbol, _Mapping]]] = ...) -> None: ...

class ProtoUpdatePriceStreamRes(_message.Message):
    __slots__ = ("payloadType", "priceStreamId")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    PRICESTREAMID_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    priceStreamId: int
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., priceStreamId: _Optional[int] = ...) -> None: ...

class ProtoCrudDynamicLeverageReq(_message.Message):
    __slots__ = ("payloadType", "operation", "leverage")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    OPERATION_FIELD_NUMBER: _ClassVar[int]
    LEVERAGE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    operation: _CSModelMessages_External_pb2.ProtoCrudOperation
    leverage: _CSModelMessages_External_pb2.ProtoDynamicLeverage
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., operation: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCrudOperation, str]] = ..., leverage: _Optional[_Union[_CSModelMessages_External_pb2.ProtoDynamicLeverage, _Mapping]] = ...) -> None: ...

class ProtoCrudDynamicLeverageRes(_message.Message):
    __slots__ = ("payloadType", "operation", "leverageId")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    OPERATION_FIELD_NUMBER: _ClassVar[int]
    LEVERAGEID_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    operation: _CSModelMessages_External_pb2.ProtoCrudOperation
    leverageId: int
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., operation: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCrudOperation, str]] = ..., leverageId: _Optional[int] = ...) -> None: ...

class ProtoCrudGSLScheduleReq(_message.Message):
    __slots__ = ("payloadType", "operation", "schedule")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    OPERATION_FIELD_NUMBER: _ClassVar[int]
    SCHEDULE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    operation: _CSModelMessages_External_pb2.ProtoCrudOperation
    schedule: _CSModelMessages_External_pb2.ProtoGSLSchedule
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., operation: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCrudOperation, str]] = ..., schedule: _Optional[_Union[_CSModelMessages_External_pb2.ProtoGSLSchedule, _Mapping]] = ...) -> None: ...

class ProtoCrudGSLScheduleRes(_message.Message):
    __slots__ = ("payloadType", "operation", "scheduleId")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    OPERATION_FIELD_NUMBER: _ClassVar[int]
    SCHEDULEID_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    operation: _CSModelMessages_External_pb2.ProtoCrudOperation
    scheduleId: int
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., operation: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCrudOperation, str]] = ..., scheduleId: _Optional[int] = ...) -> None: ...

class ProtoTraderChangedEvent(_message.Message):
    __slots__ = ("payloadType", "trader", "operation")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    TRADER_FIELD_NUMBER: _ClassVar[int]
    OPERATION_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    trader: _CSModelMessages_External_pb2.ProtoTrader
    operation: _CSModelMessages_External_pb2.ProtoCrudOperation
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., trader: _Optional[_Union[_CSModelMessages_External_pb2.ProtoTrader, _Mapping]] = ..., operation: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCrudOperation, str]] = ...) -> None: ...

class ProtoGroupChangedEvent(_message.Message):
    __slots__ = ("payloadType", "group", "operation")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    GROUP_FIELD_NUMBER: _ClassVar[int]
    OPERATION_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    group: _CSModelMessages_External_pb2.ProtoGroup
    operation: _CSModelMessages_External_pb2.ProtoCrudOperation
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., group: _Optional[_Union[_CSModelMessages_External_pb2.ProtoGroup, _Mapping]] = ..., operation: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCrudOperation, str]] = ...) -> None: ...

class ProtoManagerSymbolChangedEvent(_message.Message):
    __slots__ = ("payloadType", "symbol", "operation")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    SYMBOL_FIELD_NUMBER: _ClassVar[int]
    OPERATION_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    symbol: _CSModelMessages_External_pb2.ProtoManagerSymbol
    operation: _CSModelMessages_External_pb2.ProtoCrudOperation
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., symbol: _Optional[_Union[_CSModelMessages_External_pb2.ProtoManagerSymbol, _Mapping]] = ..., operation: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCrudOperation, str]] = ...) -> None: ...

class ProtoManagerChangedEvent(_message.Message):
    __slots__ = ("payloadType", "manager", "operation")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    MANAGER_FIELD_NUMBER: _ClassVar[int]
    OPERATION_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    manager: _CSModelMessages_External_pb2.ProtoManager
    operation: _CSModelMessages_External_pb2.ProtoCrudOperation
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., manager: _Optional[_Union[_CSModelMessages_External_pb2.ProtoManager, _Mapping]] = ..., operation: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCrudOperation, str]] = ...) -> None: ...

class ProtoServerSettingsChangedEvent(_message.Message):
    __slots__ = ("payloadType", "serverSetting")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    SERVERSETTING_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    serverSetting: _containers.RepeatedCompositeFieldContainer[_CSModelMessages_External_pb2.ProtoServerSetting]
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., serverSetting: _Optional[_Iterable[_Union[_CSModelMessages_External_pb2.ProtoServerSetting, _Mapping]]] = ...) -> None: ...

class ProtoPriceStreamChangedEvent(_message.Message):
    __slots__ = ("payloadType", "priceStream", "operation")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    PRICESTREAM_FIELD_NUMBER: _ClassVar[int]
    OPERATION_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    priceStream: _CSModelMessages_External_pb2.ProtoPriceStream
    operation: _CSModelMessages_External_pb2.ProtoCrudOperation
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., priceStream: _Optional[_Union[_CSModelMessages_External_pb2.ProtoPriceStream, _Mapping]] = ..., operation: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCrudOperation, str]] = ...) -> None: ...

class ProtoDynamicLeverageChangedEvent(_message.Message):
    __slots__ = ("payloadType", "leverage", "operation")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    LEVERAGE_FIELD_NUMBER: _ClassVar[int]
    OPERATION_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    leverage: _CSModelMessages_External_pb2.ProtoDynamicLeverage
    operation: _CSModelMessages_External_pb2.ProtoCrudOperation
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., leverage: _Optional[_Union[_CSModelMessages_External_pb2.ProtoDynamicLeverage, _Mapping]] = ..., operation: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCrudOperation, str]] = ...) -> None: ...

class ProtoGSLScheduleChangedEvent(_message.Message):
    __slots__ = ("payloadType", "schedule", "operation")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    SCHEDULE_FIELD_NUMBER: _ClassVar[int]
    OPERATION_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    schedule: _CSModelMessages_External_pb2.ProtoGSLSchedule
    operation: _CSModelMessages_External_pb2.ProtoCrudOperation
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., schedule: _Optional[_Union[_CSModelMessages_External_pb2.ProtoGSLSchedule, _Mapping]] = ..., operation: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCrudOperation, str]] = ...) -> None: ...

class ProtoTraderPermissionLoseEvent(_message.Message):
    __slots__ = ("payloadType", "traderId")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    TRADERID_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    traderId: int
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., traderId: _Optional[int] = ...) -> None: ...

class ProtoAssetChangedEvent(_message.Message):
    __slots__ = ("payloadType", "asset", "operation")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    ASSET_FIELD_NUMBER: _ClassVar[int]
    OPERATION_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    asset: _CSModelMessages_External_pb2.ProtoAsset
    operation: _CSModelMessages_External_pb2.ProtoCrudOperation
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., asset: _Optional[_Union[_CSModelMessages_External_pb2.ProtoAsset, _Mapping]] = ..., operation: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCrudOperation, str]] = ...) -> None: ...

class ProtoLiquidityFeedSymbolChangedEvent(_message.Message):
    __slots__ = ("payloadType", "liquidityFeedSymbol", "operation")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    LIQUIDITYFEEDSYMBOL_FIELD_NUMBER: _ClassVar[int]
    OPERATION_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    liquidityFeedSymbol: _CSModelMessages_External_pb2.ProtoLiquidityFeedSymbol
    operation: _CSModelMessages_External_pb2.ProtoCrudOperation
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., liquidityFeedSymbol: _Optional[_Union[_CSModelMessages_External_pb2.ProtoLiquidityFeedSymbol, _Mapping]] = ..., operation: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCrudOperation, str]] = ...) -> None: ...

class ProtoSwapAndDividendProfileChangedEvent(_message.Message):
    __slots__ = ("payloadType", "swapAndDividendProfile", "operation")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    SWAPANDDIVIDENDPROFILE_FIELD_NUMBER: _ClassVar[int]
    OPERATION_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    swapAndDividendProfile: _CSModelMessages_External_pb2.ProtoSwapAndDividendProfile
    operation: _CSModelMessages_External_pb2.ProtoCrudOperation
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., swapAndDividendProfile: _Optional[_Union[_CSModelMessages_External_pb2.ProtoSwapAndDividendProfile, _Mapping]] = ..., operation: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCrudOperation, str]] = ...) -> None: ...

class ProtoTraderByIdReq(_message.Message):
    __slots__ = ("payloadType", "traderId")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    TRADERID_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    traderId: _containers.RepeatedScalarFieldContainer[int]
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., traderId: _Optional[_Iterable[int]] = ...) -> None: ...

class ProtoTraderByIdRes(_message.Message):
    __slots__ = ("payloadType", "trader")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    TRADER_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    trader: _containers.RepeatedCompositeFieldContainer[_CSModelMessages_External_pb2.ProtoTrader]
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., trader: _Optional[_Iterable[_Union[_CSModelMessages_External_pb2.ProtoTrader, _Mapping]]] = ...) -> None: ...

class ProtoGroupByIdReq(_message.Message):
    __slots__ = ("payloadType", "groupId")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    GROUPID_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    groupId: int
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., groupId: _Optional[int] = ...) -> None: ...

class ProtoGroupByIdRes(_message.Message):
    __slots__ = ("payloadType", "group")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    GROUP_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    group: _CSModelMessages_External_pb2.ProtoGroup
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., group: _Optional[_Union[_CSModelMessages_External_pb2.ProtoGroup, _Mapping]] = ...) -> None: ...

class ProtoCountryListReq(_message.Message):
    __slots__ = ("payloadType",)
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ...) -> None: ...

class ProtoCountryListRes(_message.Message):
    __slots__ = ("payloadType", "country")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    COUNTRY_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    country: _containers.RepeatedCompositeFieldContainer[_CSModelMessages_External_pb2.ProtoCountry]
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., country: _Optional[_Iterable[_Union[_CSModelMessages_External_pb2.ProtoCountry, _Mapping]]] = ...) -> None: ...

class ProtoVersionReq(_message.Message):
    __slots__ = ("payloadType",)
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ...) -> None: ...

class ProtoVersionRes(_message.Message):
    __slots__ = ("payloadType", "version")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    VERSION_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    version: str
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., version: _Optional[str] = ...) -> None: ...

class ProtoAssetClassListReq(_message.Message):
    __slots__ = ("payloadType",)
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ...) -> None: ...

class ProtoAssetClassListRes(_message.Message):
    __slots__ = ("payloadType", "assetClass")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    ASSETCLASS_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    assetClass: _containers.RepeatedCompositeFieldContainer[_CSModelMessages_External_pb2.ProtoAssetClass]
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., assetClass: _Optional[_Iterable[_Union[_CSModelMessages_External_pb2.ProtoAssetClass, _Mapping]]] = ...) -> None: ...

class ProtoOrderManagerListReq(_message.Message):
    __slots__ = ("payloadType", "fromTimestamp", "toTimestamp", "traderId")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    FROMTIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    TOTIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    TRADERID_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    fromTimestamp: int
    toTimestamp: int
    traderId: int
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., fromTimestamp: _Optional[int] = ..., toTimestamp: _Optional[int] = ..., traderId: _Optional[int] = ...) -> None: ...

class ProtoOrderManagerListRes(_message.Message):
    __slots__ = ("payloadType", "order", "hasMore")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    ORDER_FIELD_NUMBER: _ClassVar[int]
    HASMORE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    order: _containers.RepeatedCompositeFieldContainer[_CSModelMessages_External_pb2.ProtoOrder]
    hasMore: bool
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., order: _Optional[_Iterable[_Union[_CSModelMessages_External_pb2.ProtoOrder, _Mapping]]] = ..., hasMore: bool = ...) -> None: ...

class ProtoManagerGetDealReq(_message.Message):
    __slots__ = ("payloadType", "dealId")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    DEALID_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    dealId: int
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., dealId: _Optional[int] = ...) -> None: ...

class ProtoManagerGetDealRes(_message.Message):
    __slots__ = ("payloadType", "deal")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    DEAL_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    deal: _CSModelMessages_External_pb2.ProtoDeal
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., deal: _Optional[_Union[_CSModelMessages_External_pb2.ProtoDeal, _Mapping]] = ...) -> None: ...

class ProtoManagerClosedPositionListReq(_message.Message):
    __slots__ = ("payloadType", "fromTimestamp", "toTimestamp", "traderId")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    FROMTIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    TOTIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    TRADERID_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    fromTimestamp: int
    toTimestamp: int
    traderId: int
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., fromTimestamp: _Optional[int] = ..., toTimestamp: _Optional[int] = ..., traderId: _Optional[int] = ...) -> None: ...

class ProtoManagerClosedPositionListRes(_message.Message):
    __slots__ = ("payloadType", "position", "hasMore")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    POSITION_FIELD_NUMBER: _ClassVar[int]
    HASMORE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    position: _containers.RepeatedCompositeFieldContainer[_CSModelMessages_External_pb2.ProtoPosition]
    hasMore: bool
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., position: _Optional[_Iterable[_Union[_CSModelMessages_External_pb2.ProtoPosition, _Mapping]]] = ..., hasMore: bool = ...) -> None: ...

class ProtoPositionDetailsLiteReq(_message.Message):
    __slots__ = ("payloadType", "positionId")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    POSITIONID_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    positionId: int
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., positionId: _Optional[int] = ...) -> None: ...

class ProtoPositionDetailsLiteRes(_message.Message):
    __slots__ = ("payloadType", "stopLossTakeProfitChangeRecord", "swapCalculationRecord", "position")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    STOPLOSSTAKEPROFITCHANGERECORD_FIELD_NUMBER: _ClassVar[int]
    SWAPCALCULATIONRECORD_FIELD_NUMBER: _ClassVar[int]
    POSITION_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    stopLossTakeProfitChangeRecord: _containers.RepeatedCompositeFieldContainer[_CSModelMessages_External_pb2.ProtoStopLossTakeProfitChangeRecord]
    swapCalculationRecord: _containers.RepeatedCompositeFieldContainer[_CSModelMessages_External_pb2.ProtoSwapCalculationRecord]
    position: _CSModelMessages_External_pb2.ProtoPosition
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., stopLossTakeProfitChangeRecord: _Optional[_Iterable[_Union[_CSModelMessages_External_pb2.ProtoStopLossTakeProfitChangeRecord, _Mapping]]] = ..., swapCalculationRecord: _Optional[_Iterable[_Union[_CSModelMessages_External_pb2.ProtoSwapCalculationRecord, _Mapping]]] = ..., position: _Optional[_Union[_CSModelMessages_External_pb2.ProtoPosition, _Mapping]] = ...) -> None: ...

class ProtoManagerNewOrderReq(_message.Message):
    __slots__ = ("payloadType", "traderId", "symbolId", "orderType", "tradeSide", "volume", "limitPrice", "stopPrice", "timeInForce", "expirationTimestamp", "stopLoss", "takeProfit", "comment", "method", "baseSlippagePrice", "label", "channel", "positionId", "clientOrderId", "clientToken", "relativeStopLoss", "relativeTakeProfit", "trailingStopLoss", "stopTriggerMethod", "stopLossTriggerMethod", "slippageInPoints", "desiredOpenTimestamp")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    TRADERID_FIELD_NUMBER: _ClassVar[int]
    SYMBOLID_FIELD_NUMBER: _ClassVar[int]
    ORDERTYPE_FIELD_NUMBER: _ClassVar[int]
    TRADESIDE_FIELD_NUMBER: _ClassVar[int]
    VOLUME_FIELD_NUMBER: _ClassVar[int]
    LIMITPRICE_FIELD_NUMBER: _ClassVar[int]
    STOPPRICE_FIELD_NUMBER: _ClassVar[int]
    TIMEINFORCE_FIELD_NUMBER: _ClassVar[int]
    EXPIRATIONTIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    STOPLOSS_FIELD_NUMBER: _ClassVar[int]
    TAKEPROFIT_FIELD_NUMBER: _ClassVar[int]
    COMMENT_FIELD_NUMBER: _ClassVar[int]
    METHOD_FIELD_NUMBER: _ClassVar[int]
    BASESLIPPAGEPRICE_FIELD_NUMBER: _ClassVar[int]
    LABEL_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_FIELD_NUMBER: _ClassVar[int]
    POSITIONID_FIELD_NUMBER: _ClassVar[int]
    CLIENTORDERID_FIELD_NUMBER: _ClassVar[int]
    CLIENTTOKEN_FIELD_NUMBER: _ClassVar[int]
    RELATIVESTOPLOSS_FIELD_NUMBER: _ClassVar[int]
    RELATIVETAKEPROFIT_FIELD_NUMBER: _ClassVar[int]
    TRAILINGSTOPLOSS_FIELD_NUMBER: _ClassVar[int]
    STOPTRIGGERMETHOD_FIELD_NUMBER: _ClassVar[int]
    STOPLOSSTRIGGERMETHOD_FIELD_NUMBER: _ClassVar[int]
    SLIPPAGEINPOINTS_FIELD_NUMBER: _ClassVar[int]
    DESIREDOPENTIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    traderId: int
    symbolId: int
    orderType: _CSModelMessages_External_pb2.ProtoOrderType
    tradeSide: _CSModelMessages_External_pb2.ProtoTradeSide
    volume: int
    limitPrice: float
    stopPrice: float
    timeInForce: _CSModelMessages_External_pb2.ProtoTimeInForce
    expirationTimestamp: int
    stopLoss: float
    takeProfit: float
    comment: str
    method: str
    baseSlippagePrice: float
    label: str
    channel: str
    positionId: int
    clientOrderId: str
    clientToken: str
    relativeStopLoss: int
    relativeTakeProfit: int
    trailingStopLoss: bool
    stopTriggerMethod: _CSModelMessages_External_pb2.ProtoOrderTriggerMethod
    stopLossTriggerMethod: _CSModelMessages_External_pb2.ProtoOrderTriggerMethod
    slippageInPoints: int
    desiredOpenTimestamp: int
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., traderId: _Optional[int] = ..., symbolId: _Optional[int] = ..., orderType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoOrderType, str]] = ..., tradeSide: _Optional[_Union[_CSModelMessages_External_pb2.ProtoTradeSide, str]] = ..., volume: _Optional[int] = ..., limitPrice: _Optional[float] = ..., stopPrice: _Optional[float] = ..., timeInForce: _Optional[_Union[_CSModelMessages_External_pb2.ProtoTimeInForce, str]] = ..., expirationTimestamp: _Optional[int] = ..., stopLoss: _Optional[float] = ..., takeProfit: _Optional[float] = ..., comment: _Optional[str] = ..., method: _Optional[str] = ..., baseSlippagePrice: _Optional[float] = ..., label: _Optional[str] = ..., channel: _Optional[str] = ..., positionId: _Optional[int] = ..., clientOrderId: _Optional[str] = ..., clientToken: _Optional[str] = ..., relativeStopLoss: _Optional[int] = ..., relativeTakeProfit: _Optional[int] = ..., trailingStopLoss: bool = ..., stopTriggerMethod: _Optional[_Union[_CSModelMessages_External_pb2.ProtoOrderTriggerMethod, str]] = ..., stopLossTriggerMethod: _Optional[_Union[_CSModelMessages_External_pb2.ProtoOrderTriggerMethod, str]] = ..., slippageInPoints: _Optional[int] = ..., desiredOpenTimestamp: _Optional[int] = ...) -> None: ...

class ProtoManagerAmendOrderReq(_message.Message):
    __slots__ = ("payloadType", "traderId", "orderId", "timeInForce", "limitPrice", "stopPrice", "expirationTimestamp", "stopLoss", "takeProfit", "comment", "channel", "relativeStopLoss", "relativeTakeProfit", "volume", "trailingStopLoss", "stopTriggerMethod", "stopLossTriggerMethod", "slippageInPoints", "desiredOpenTimestamp")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    TRADERID_FIELD_NUMBER: _ClassVar[int]
    ORDERID_FIELD_NUMBER: _ClassVar[int]
    TIMEINFORCE_FIELD_NUMBER: _ClassVar[int]
    LIMITPRICE_FIELD_NUMBER: _ClassVar[int]
    STOPPRICE_FIELD_NUMBER: _ClassVar[int]
    EXPIRATIONTIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    STOPLOSS_FIELD_NUMBER: _ClassVar[int]
    TAKEPROFIT_FIELD_NUMBER: _ClassVar[int]
    COMMENT_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_FIELD_NUMBER: _ClassVar[int]
    RELATIVESTOPLOSS_FIELD_NUMBER: _ClassVar[int]
    RELATIVETAKEPROFIT_FIELD_NUMBER: _ClassVar[int]
    VOLUME_FIELD_NUMBER: _ClassVar[int]
    TRAILINGSTOPLOSS_FIELD_NUMBER: _ClassVar[int]
    STOPTRIGGERMETHOD_FIELD_NUMBER: _ClassVar[int]
    STOPLOSSTRIGGERMETHOD_FIELD_NUMBER: _ClassVar[int]
    SLIPPAGEINPOINTS_FIELD_NUMBER: _ClassVar[int]
    DESIREDOPENTIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    traderId: int
    orderId: int
    timeInForce: _CSModelMessages_External_pb2.ProtoTimeInForce
    limitPrice: float
    stopPrice: float
    expirationTimestamp: int
    stopLoss: float
    takeProfit: float
    comment: str
    channel: str
    relativeStopLoss: int
    relativeTakeProfit: int
    volume: int
    trailingStopLoss: bool
    stopTriggerMethod: _CSModelMessages_External_pb2.ProtoOrderTriggerMethod
    stopLossTriggerMethod: _CSModelMessages_External_pb2.ProtoOrderTriggerMethod
    slippageInPoints: int
    desiredOpenTimestamp: int
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., traderId: _Optional[int] = ..., orderId: _Optional[int] = ..., timeInForce: _Optional[_Union[_CSModelMessages_External_pb2.ProtoTimeInForce, str]] = ..., limitPrice: _Optional[float] = ..., stopPrice: _Optional[float] = ..., expirationTimestamp: _Optional[int] = ..., stopLoss: _Optional[float] = ..., takeProfit: _Optional[float] = ..., comment: _Optional[str] = ..., channel: _Optional[str] = ..., relativeStopLoss: _Optional[int] = ..., relativeTakeProfit: _Optional[int] = ..., volume: _Optional[int] = ..., trailingStopLoss: bool = ..., stopTriggerMethod: _Optional[_Union[_CSModelMessages_External_pb2.ProtoOrderTriggerMethod, str]] = ..., stopLossTriggerMethod: _Optional[_Union[_CSModelMessages_External_pb2.ProtoOrderTriggerMethod, str]] = ..., slippageInPoints: _Optional[int] = ..., desiredOpenTimestamp: _Optional[int] = ...) -> None: ...

class ProtoManagerCancelOrderReq(_message.Message):
    __slots__ = ("payloadType", "traderId", "orderId")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    TRADERID_FIELD_NUMBER: _ClassVar[int]
    ORDERID_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    traderId: int
    orderId: int
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., traderId: _Optional[int] = ..., orderId: _Optional[int] = ...) -> None: ...

class ProtoManagerAmendPositionReq(_message.Message):
    __slots__ = ("payloadType", "traderId", "positionId", "stopLoss", "takeProfit", "channel", "trailingStopLoss", "stopLossTriggerMethod")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    TRADERID_FIELD_NUMBER: _ClassVar[int]
    POSITIONID_FIELD_NUMBER: _ClassVar[int]
    STOPLOSS_FIELD_NUMBER: _ClassVar[int]
    TAKEPROFIT_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_FIELD_NUMBER: _ClassVar[int]
    TRAILINGSTOPLOSS_FIELD_NUMBER: _ClassVar[int]
    STOPLOSSTRIGGERMETHOD_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    traderId: int
    positionId: int
    stopLoss: float
    takeProfit: float
    channel: str
    trailingStopLoss: bool
    stopLossTriggerMethod: _CSModelMessages_External_pb2.ProtoOrderTriggerMethod
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., traderId: _Optional[int] = ..., positionId: _Optional[int] = ..., stopLoss: _Optional[float] = ..., takeProfit: _Optional[float] = ..., channel: _Optional[str] = ..., trailingStopLoss: bool = ..., stopLossTriggerMethod: _Optional[_Union[_CSModelMessages_External_pb2.ProtoOrderTriggerMethod, str]] = ...) -> None: ...

class ProtoManagerClosePositionReq(_message.Message):
    __slots__ = ("payloadType", "traderId", "positionId", "volume", "channel")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    TRADERID_FIELD_NUMBER: _ClassVar[int]
    POSITIONID_FIELD_NUMBER: _ClassVar[int]
    VOLUME_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    traderId: int
    positionId: int
    volume: int
    channel: str
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., traderId: _Optional[int] = ..., positionId: _Optional[int] = ..., volume: _Optional[int] = ..., channel: _Optional[str] = ...) -> None: ...

class ProtoOrderErrorEvent(_message.Message):
    __slots__ = ("payloadType", "errorCode", "orderId", "traderId", "positionId", "description")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    ERRORCODE_FIELD_NUMBER: _ClassVar[int]
    ORDERID_FIELD_NUMBER: _ClassVar[int]
    TRADERID_FIELD_NUMBER: _ClassVar[int]
    POSITIONID_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    errorCode: str
    orderId: int
    traderId: int
    positionId: int
    description: str
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., errorCode: _Optional[str] = ..., orderId: _Optional[int] = ..., traderId: _Optional[int] = ..., positionId: _Optional[int] = ..., description: _Optional[str] = ...) -> None: ...

class ProtoTraderLogonEvent(_message.Message):
    __slots__ = ("payloadType", "tradeSessionInfo")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    TRADESESSIONINFO_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    tradeSessionInfo: _CSModelMessages_External_pb2.ProtoTraderSessionInfo
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., tradeSessionInfo: _Optional[_Union[_CSModelMessages_External_pb2.ProtoTraderSessionInfo, _Mapping]] = ...) -> None: ...

class ProtoTraderLogoutEvent(_message.Message):
    __slots__ = ("payloadType", "sessionId", "traderId", "isOnline")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    SESSIONID_FIELD_NUMBER: _ClassVar[int]
    TRADERID_FIELD_NUMBER: _ClassVar[int]
    ISONLINE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    sessionId: int
    traderId: int
    isOnline: bool
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., sessionId: _Optional[int] = ..., traderId: _Optional[int] = ..., isOnline: bool = ...) -> None: ...

class ProtoManagerChangeBonusReq(_message.Message):
    __slots__ = ("payloadType", "traderId", "amount", "comment", "type", "externalNote", "newWay", "owner")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    TRADERID_FIELD_NUMBER: _ClassVar[int]
    AMOUNT_FIELD_NUMBER: _ClassVar[int]
    COMMENT_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    EXTERNALNOTE_FIELD_NUMBER: _ClassVar[int]
    NEWWAY_FIELD_NUMBER: _ClassVar[int]
    OWNER_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    traderId: int
    amount: int
    comment: str
    type: _CSModelMessages_External_pb2.ProtoChangeBonusType
    externalNote: str
    newWay: bool
    owner: _CSModelMessages_External_pb2.ProtoBonusOwner
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., traderId: _Optional[int] = ..., amount: _Optional[int] = ..., comment: _Optional[str] = ..., type: _Optional[_Union[_CSModelMessages_External_pb2.ProtoChangeBonusType, str]] = ..., externalNote: _Optional[str] = ..., newWay: bool = ..., owner: _Optional[_Union[_CSModelMessages_External_pb2.ProtoBonusOwner, str]] = ...) -> None: ...

class ProtoManagerChangeBonusRes(_message.Message):
    __slots__ = ("payloadType", "traderId", "bonusHistoryId")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    TRADERID_FIELD_NUMBER: _ClassVar[int]
    BONUSHISTORYID_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    traderId: int
    bonusHistoryId: int
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., traderId: _Optional[int] = ..., bonusHistoryId: _Optional[int] = ...) -> None: ...

class ProtoSymbolCategoryListReq(_message.Message):
    __slots__ = ("payloadType",)
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ...) -> None: ...

class ProtoSymbolCategoryListRes(_message.Message):
    __slots__ = ("payloadType", "categories")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    CATEGORIES_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    categories: _containers.RepeatedCompositeFieldContainer[_CSModelMessages_External_pb2.ProtoSymbolCategory]
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., categories: _Optional[_Iterable[_Union[_CSModelMessages_External_pb2.ProtoSymbolCategory, _Mapping]]] = ...) -> None: ...

class ProtoGetSymbolsForConversionReq(_message.Message):
    __slots__ = ("payloadType", "firstAssetId", "lastAssetId")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    FIRSTASSETID_FIELD_NUMBER: _ClassVar[int]
    LASTASSETID_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    firstAssetId: int
    lastAssetId: int
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., firstAssetId: _Optional[int] = ..., lastAssetId: _Optional[int] = ...) -> None: ...

class ProtoGetSymbolsForConversionRes(_message.Message):
    __slots__ = ("payloadType", "symbol")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    SYMBOL_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    symbol: _containers.RepeatedCompositeFieldContainer[_CSModelMessages_External_pb2.ProtoLightSymbol]
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., symbol: _Optional[_Iterable[_Union[_CSModelMessages_External_pb2.ProtoLightSymbol, _Mapping]]] = ...) -> None: ...

class ProtoDealingSettingsReq(_message.Message):
    __slots__ = ("payloadType",)
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ...) -> None: ...

class ProtoDealingSettingsRes(_message.Message):
    __slots__ = ("payloadType", "alwaysManualEnabled", "minGapTolerance", "maxGapTolerance", "symbol", "manualDealTimeout", "manualDealTimeoutAction")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    ALWAYSMANUALENABLED_FIELD_NUMBER: _ClassVar[int]
    MINGAPTOLERANCE_FIELD_NUMBER: _ClassVar[int]
    MAXGAPTOLERANCE_FIELD_NUMBER: _ClassVar[int]
    SYMBOL_FIELD_NUMBER: _ClassVar[int]
    MANUALDEALTIMEOUT_FIELD_NUMBER: _ClassVar[int]
    MANUALDEALTIMEOUTACTION_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    alwaysManualEnabled: bool
    minGapTolerance: int
    maxGapTolerance: int
    symbol: _containers.RepeatedCompositeFieldContainer[_CSModelMessages_External_pb2.ProtoDealingSymbol]
    manualDealTimeout: int
    manualDealTimeoutAction: _CSModelMessages_External_pb2.ProtoManualDealTimeoutAction
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., alwaysManualEnabled: bool = ..., minGapTolerance: _Optional[int] = ..., maxGapTolerance: _Optional[int] = ..., symbol: _Optional[_Iterable[_Union[_CSModelMessages_External_pb2.ProtoDealingSymbol, _Mapping]]] = ..., manualDealTimeout: _Optional[int] = ..., manualDealTimeoutAction: _Optional[_Union[_CSModelMessages_External_pb2.ProtoManualDealTimeoutAction, str]] = ...) -> None: ...

class ProtoUpdateDealingSettingsReq(_message.Message):
    __slots__ = ("payloadType", "alwaysManualEnabled", "minGapTolerance", "maxGapTolerance", "symbol", "manualDealTimeout", "manualDealTimeoutAction")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    ALWAYSMANUALENABLED_FIELD_NUMBER: _ClassVar[int]
    MINGAPTOLERANCE_FIELD_NUMBER: _ClassVar[int]
    MAXGAPTOLERANCE_FIELD_NUMBER: _ClassVar[int]
    SYMBOL_FIELD_NUMBER: _ClassVar[int]
    MANUALDEALTIMEOUT_FIELD_NUMBER: _ClassVar[int]
    MANUALDEALTIMEOUTACTION_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    alwaysManualEnabled: bool
    minGapTolerance: int
    maxGapTolerance: int
    symbol: _containers.RepeatedCompositeFieldContainer[_CSModelMessages_External_pb2.ProtoDealingSymbol]
    manualDealTimeout: int
    manualDealTimeoutAction: _CSModelMessages_External_pb2.ProtoManualDealTimeoutAction
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., alwaysManualEnabled: bool = ..., minGapTolerance: _Optional[int] = ..., maxGapTolerance: _Optional[int] = ..., symbol: _Optional[_Iterable[_Union[_CSModelMessages_External_pb2.ProtoDealingSymbol, _Mapping]]] = ..., manualDealTimeout: _Optional[int] = ..., manualDealTimeoutAction: _Optional[_Union[_CSModelMessages_External_pb2.ProtoManualDealTimeoutAction, str]] = ...) -> None: ...

class ProtoUpdateDealingSettingsRes(_message.Message):
    __slots__ = ("payloadType",)
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ...) -> None: ...

class ProtoDealingSettingsUpdatedEvent(_message.Message):
    __slots__ = ("payloadType", "alwaysManualEnabled", "minGapTolerance", "maxGapTolerance", "symbol", "manualDealTimeout", "manualDealTimeoutAction")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    ALWAYSMANUALENABLED_FIELD_NUMBER: _ClassVar[int]
    MINGAPTOLERANCE_FIELD_NUMBER: _ClassVar[int]
    MAXGAPTOLERANCE_FIELD_NUMBER: _ClassVar[int]
    SYMBOL_FIELD_NUMBER: _ClassVar[int]
    MANUALDEALTIMEOUT_FIELD_NUMBER: _ClassVar[int]
    MANUALDEALTIMEOUTACTION_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    alwaysManualEnabled: bool
    minGapTolerance: int
    maxGapTolerance: int
    symbol: _containers.RepeatedCompositeFieldContainer[_CSModelMessages_External_pb2.ProtoDealingSymbol]
    manualDealTimeout: int
    manualDealTimeoutAction: _CSModelMessages_External_pb2.ProtoManualDealTimeoutAction
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., alwaysManualEnabled: bool = ..., minGapTolerance: _Optional[int] = ..., maxGapTolerance: _Optional[int] = ..., symbol: _Optional[_Iterable[_Union[_CSModelMessages_External_pb2.ProtoDealingSymbol, _Mapping]]] = ..., manualDealTimeout: _Optional[int] = ..., manualDealTimeoutAction: _Optional[_Union[_CSModelMessages_External_pb2.ProtoManualDealTimeoutAction, str]] = ...) -> None: ...

class ProtoManualDealListReq(_message.Message):
    __slots__ = ("payloadType",)
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ...) -> None: ...

class ProtoManualDealListRes(_message.Message):
    __slots__ = ("payloadType", "deal")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    DEAL_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    deal: _containers.RepeatedCompositeFieldContainer[_CSModelMessages_External_pb2.ProtoManualDeal]
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., deal: _Optional[_Iterable[_Union[_CSModelMessages_External_pb2.ProtoManualDeal, _Mapping]]] = ...) -> None: ...

class ProtoNewManualDealEvent(_message.Message):
    __slots__ = ("payloadType", "traderId", "traderLogin", "traderName", "positionId", "symbolId", "orderId", "orderType", "tradeSide", "bookType", "closingOrder", "guaranteedStopLoss", "checkTolerance", "limitPrice", "desiredVWAP", "dealId", "volume", "stake", "triggerPrice", "groupId", "comment", "reason", "timestamp", "markup", "stopOut", "closeWithPID", "depositAssetId")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    TRADERID_FIELD_NUMBER: _ClassVar[int]
    TRADERLOGIN_FIELD_NUMBER: _ClassVar[int]
    TRADERNAME_FIELD_NUMBER: _ClassVar[int]
    POSITIONID_FIELD_NUMBER: _ClassVar[int]
    SYMBOLID_FIELD_NUMBER: _ClassVar[int]
    ORDERID_FIELD_NUMBER: _ClassVar[int]
    ORDERTYPE_FIELD_NUMBER: _ClassVar[int]
    TRADESIDE_FIELD_NUMBER: _ClassVar[int]
    BOOKTYPE_FIELD_NUMBER: _ClassVar[int]
    CLOSINGORDER_FIELD_NUMBER: _ClassVar[int]
    GUARANTEEDSTOPLOSS_FIELD_NUMBER: _ClassVar[int]
    CHECKTOLERANCE_FIELD_NUMBER: _ClassVar[int]
    LIMITPRICE_FIELD_NUMBER: _ClassVar[int]
    DESIREDVWAP_FIELD_NUMBER: _ClassVar[int]
    DEALID_FIELD_NUMBER: _ClassVar[int]
    VOLUME_FIELD_NUMBER: _ClassVar[int]
    STAKE_FIELD_NUMBER: _ClassVar[int]
    TRIGGERPRICE_FIELD_NUMBER: _ClassVar[int]
    GROUPID_FIELD_NUMBER: _ClassVar[int]
    COMMENT_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    TIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    MARKUP_FIELD_NUMBER: _ClassVar[int]
    STOPOUT_FIELD_NUMBER: _ClassVar[int]
    CLOSEWITHPID_FIELD_NUMBER: _ClassVar[int]
    DEPOSITASSETID_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    traderId: int
    traderLogin: int
    traderName: str
    positionId: int
    symbolId: int
    orderId: int
    orderType: _CSModelMessages_External_pb2.ProtoOrderType
    tradeSide: _CSModelMessages_External_pb2.ProtoTradeSide
    bookType: _CSModelMessages_External_pb2.ProtoBookType
    closingOrder: bool
    guaranteedStopLoss: bool
    checkTolerance: bool
    limitPrice: int
    desiredVWAP: int
    dealId: int
    volume: int
    stake: int
    triggerPrice: int
    groupId: int
    comment: str
    reason: _CSModelMessages_External_pb2.ProtoManualDealReason
    timestamp: int
    markup: int
    stopOut: bool
    closeWithPID: int
    depositAssetId: int
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., traderId: _Optional[int] = ..., traderLogin: _Optional[int] = ..., traderName: _Optional[str] = ..., positionId: _Optional[int] = ..., symbolId: _Optional[int] = ..., orderId: _Optional[int] = ..., orderType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoOrderType, str]] = ..., tradeSide: _Optional[_Union[_CSModelMessages_External_pb2.ProtoTradeSide, str]] = ..., bookType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoBookType, str]] = ..., closingOrder: bool = ..., guaranteedStopLoss: bool = ..., checkTolerance: bool = ..., limitPrice: _Optional[int] = ..., desiredVWAP: _Optional[int] = ..., dealId: _Optional[int] = ..., volume: _Optional[int] = ..., stake: _Optional[int] = ..., triggerPrice: _Optional[int] = ..., groupId: _Optional[int] = ..., comment: _Optional[str] = ..., reason: _Optional[_Union[_CSModelMessages_External_pb2.ProtoManualDealReason, str]] = ..., timestamp: _Optional[int] = ..., markup: _Optional[int] = ..., stopOut: bool = ..., closeWithPID: _Optional[int] = ..., depositAssetId: _Optional[int] = ...) -> None: ...

class ProtoManualDealClaimReq(_message.Message):
    __slots__ = ("payloadType", "dealId")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    DEALID_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    dealId: int
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., dealId: _Optional[int] = ...) -> None: ...

class ProtoManualDealClaimRes(_message.Message):
    __slots__ = ("payloadType",)
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ...) -> None: ...

class ProtoManualDealClaimedEvent(_message.Message):
    __slots__ = ("payloadType", "dealId", "managerId", "managerLogin")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    DEALID_FIELD_NUMBER: _ClassVar[int]
    MANAGERID_FIELD_NUMBER: _ClassVar[int]
    MANAGERLOGIN_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    dealId: int
    managerId: int
    managerLogin: int
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., dealId: _Optional[int] = ..., managerId: _Optional[int] = ..., managerLogin: _Optional[int] = ...) -> None: ...

class ProtoManualDealUnclaimReq(_message.Message):
    __slots__ = ("payloadType", "dealId")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    DEALID_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    dealId: int
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., dealId: _Optional[int] = ...) -> None: ...

class ProtoManualDealUnclaimRes(_message.Message):
    __slots__ = ("payloadType",)
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ...) -> None: ...

class ProtoManualDealUnclaimedEvent(_message.Message):
    __slots__ = ("payloadType", "dealId")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    DEALID_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    dealId: int
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., dealId: _Optional[int] = ...) -> None: ...

class ProtoManualDealResetReq(_message.Message):
    __slots__ = ("payloadType", "dealId")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    DEALID_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    dealId: int
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., dealId: _Optional[int] = ...) -> None: ...

class ProtoManualDealResetRes(_message.Message):
    __slots__ = ("payloadType",)
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ...) -> None: ...

class ProtoManualDealRejectReq(_message.Message):
    __slots__ = ("payloadType", "dealId", "rejectReason")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    DEALID_FIELD_NUMBER: _ClassVar[int]
    REJECTREASON_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    dealId: int
    rejectReason: str
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., dealId: _Optional[int] = ..., rejectReason: _Optional[str] = ...) -> None: ...

class ProtoManualDealRejectRes(_message.Message):
    __slots__ = ("payloadType",)
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ...) -> None: ...

class ProtoManualDealExecuteReq(_message.Message):
    __slots__ = ("payloadType", "dealId", "price")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    DEALID_FIELD_NUMBER: _ClassVar[int]
    PRICE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    dealId: int
    price: int
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., dealId: _Optional[int] = ..., price: _Optional[int] = ...) -> None: ...

class ProtoManualDealExecuteRes(_message.Message):
    __slots__ = ("payloadType",)
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ...) -> None: ...

class ProtoManualDealProcessedEvent(_message.Message):
    __slots__ = ("payloadType", "dealId")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    DEALID_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    dealId: int
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., dealId: _Optional[int] = ...) -> None: ...

class ProtoCrudMaxAutoExecutionSizeProfileReq(_message.Message):
    __slots__ = ("payloadType", "operation", "profile")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    OPERATION_FIELD_NUMBER: _ClassVar[int]
    PROFILE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    operation: _CSModelMessages_External_pb2.ProtoCrudOperation
    profile: _CSModelMessages_External_pb2.ProtoMaxAutoExecutionSizeProfile
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., operation: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCrudOperation, str]] = ..., profile: _Optional[_Union[_CSModelMessages_External_pb2.ProtoMaxAutoExecutionSizeProfile, _Mapping]] = ...) -> None: ...

class ProtoCrudMaxAutoExecutionSizeProfileRes(_message.Message):
    __slots__ = ("payloadType", "operation", "profileId")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    OPERATION_FIELD_NUMBER: _ClassVar[int]
    PROFILEID_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    operation: _CSModelMessages_External_pb2.ProtoCrudOperation
    profileId: int
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., operation: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCrudOperation, str]] = ..., profileId: _Optional[int] = ...) -> None: ...

class ProtoMaxAutoExecutionSizeProfileChangedEvent(_message.Message):
    __slots__ = ("payloadType", "operation", "profile")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    OPERATION_FIELD_NUMBER: _ClassVar[int]
    PROFILE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    operation: _CSModelMessages_External_pb2.ProtoCrudOperation
    profile: _CSModelMessages_External_pb2.ProtoMaxAutoExecutionSizeProfile
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., operation: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCrudOperation, str]] = ..., profile: _Optional[_Union[_CSModelMessages_External_pb2.ProtoMaxAutoExecutionSizeProfile, _Mapping]] = ...) -> None: ...

class ProtoMaxAutoExecutionSizeProfileListReq(_message.Message):
    __slots__ = ("payloadType",)
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ...) -> None: ...

class ProtoMaxAutoExecutionSizeProfileListRes(_message.Message):
    __slots__ = ("payloadType", "profile")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    PROFILE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    profile: _containers.RepeatedCompositeFieldContainer[_CSModelMessages_External_pb2.ProtoMaxAutoExecutionSizeProfile]
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., profile: _Optional[_Iterable[_Union[_CSModelMessages_External_pb2.ProtoMaxAutoExecutionSizeProfile, _Mapping]]] = ...) -> None: ...

class ProtoDealerNewOrderReq(_message.Message):
    __slots__ = ("payloadType", "traderId", "symbolId", "orderType", "tradeSide", "volume", "limitPrice", "stopPrice", "timeInForce", "expirationTimestamp", "stopLoss", "takeProfit", "comment", "method", "baseSlippagePrice", "label", "channel", "positionId", "clientOrderId", "clientToken", "relativeStopLoss", "relativeTakeProfit", "stake", "desiredVWAP", "guaranteedStopLoss", "checkTolerance", "ignoreValidation", "trailingStopLoss", "stopTriggerMethod", "stopLossTriggerMethod", "slippageInPoints", "desiredOpenTimestamp")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    TRADERID_FIELD_NUMBER: _ClassVar[int]
    SYMBOLID_FIELD_NUMBER: _ClassVar[int]
    ORDERTYPE_FIELD_NUMBER: _ClassVar[int]
    TRADESIDE_FIELD_NUMBER: _ClassVar[int]
    VOLUME_FIELD_NUMBER: _ClassVar[int]
    LIMITPRICE_FIELD_NUMBER: _ClassVar[int]
    STOPPRICE_FIELD_NUMBER: _ClassVar[int]
    TIMEINFORCE_FIELD_NUMBER: _ClassVar[int]
    EXPIRATIONTIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    STOPLOSS_FIELD_NUMBER: _ClassVar[int]
    TAKEPROFIT_FIELD_NUMBER: _ClassVar[int]
    COMMENT_FIELD_NUMBER: _ClassVar[int]
    METHOD_FIELD_NUMBER: _ClassVar[int]
    BASESLIPPAGEPRICE_FIELD_NUMBER: _ClassVar[int]
    LABEL_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_FIELD_NUMBER: _ClassVar[int]
    POSITIONID_FIELD_NUMBER: _ClassVar[int]
    CLIENTORDERID_FIELD_NUMBER: _ClassVar[int]
    CLIENTTOKEN_FIELD_NUMBER: _ClassVar[int]
    RELATIVESTOPLOSS_FIELD_NUMBER: _ClassVar[int]
    RELATIVETAKEPROFIT_FIELD_NUMBER: _ClassVar[int]
    STAKE_FIELD_NUMBER: _ClassVar[int]
    DESIREDVWAP_FIELD_NUMBER: _ClassVar[int]
    GUARANTEEDSTOPLOSS_FIELD_NUMBER: _ClassVar[int]
    CHECKTOLERANCE_FIELD_NUMBER: _ClassVar[int]
    IGNOREVALIDATION_FIELD_NUMBER: _ClassVar[int]
    TRAILINGSTOPLOSS_FIELD_NUMBER: _ClassVar[int]
    STOPTRIGGERMETHOD_FIELD_NUMBER: _ClassVar[int]
    STOPLOSSTRIGGERMETHOD_FIELD_NUMBER: _ClassVar[int]
    SLIPPAGEINPOINTS_FIELD_NUMBER: _ClassVar[int]
    DESIREDOPENTIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    traderId: int
    symbolId: int
    orderType: _CSModelMessages_External_pb2.ProtoOrderType
    tradeSide: _CSModelMessages_External_pb2.ProtoTradeSide
    volume: int
    limitPrice: float
    stopPrice: float
    timeInForce: _CSModelMessages_External_pb2.ProtoTimeInForce
    expirationTimestamp: int
    stopLoss: float
    takeProfit: float
    comment: str
    method: str
    baseSlippagePrice: float
    label: str
    channel: str
    positionId: int
    clientOrderId: str
    clientToken: str
    relativeStopLoss: int
    relativeTakeProfit: int
    stake: int
    desiredVWAP: float
    guaranteedStopLoss: bool
    checkTolerance: bool
    ignoreValidation: bool
    trailingStopLoss: bool
    stopTriggerMethod: _CSModelMessages_External_pb2.ProtoOrderTriggerMethod
    stopLossTriggerMethod: _CSModelMessages_External_pb2.ProtoOrderTriggerMethod
    slippageInPoints: int
    desiredOpenTimestamp: int
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., traderId: _Optional[int] = ..., symbolId: _Optional[int] = ..., orderType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoOrderType, str]] = ..., tradeSide: _Optional[_Union[_CSModelMessages_External_pb2.ProtoTradeSide, str]] = ..., volume: _Optional[int] = ..., limitPrice: _Optional[float] = ..., stopPrice: _Optional[float] = ..., timeInForce: _Optional[_Union[_CSModelMessages_External_pb2.ProtoTimeInForce, str]] = ..., expirationTimestamp: _Optional[int] = ..., stopLoss: _Optional[float] = ..., takeProfit: _Optional[float] = ..., comment: _Optional[str] = ..., method: _Optional[str] = ..., baseSlippagePrice: _Optional[float] = ..., label: _Optional[str] = ..., channel: _Optional[str] = ..., positionId: _Optional[int] = ..., clientOrderId: _Optional[str] = ..., clientToken: _Optional[str] = ..., relativeStopLoss: _Optional[int] = ..., relativeTakeProfit: _Optional[int] = ..., stake: _Optional[int] = ..., desiredVWAP: _Optional[float] = ..., guaranteedStopLoss: bool = ..., checkTolerance: bool = ..., ignoreValidation: bool = ..., trailingStopLoss: bool = ..., stopTriggerMethod: _Optional[_Union[_CSModelMessages_External_pb2.ProtoOrderTriggerMethod, str]] = ..., stopLossTriggerMethod: _Optional[_Union[_CSModelMessages_External_pb2.ProtoOrderTriggerMethod, str]] = ..., slippageInPoints: _Optional[int] = ..., desiredOpenTimestamp: _Optional[int] = ...) -> None: ...

class ProtoDealerAmendOrderReq(_message.Message):
    __slots__ = ("payloadType", "ignoreValidation", "traderId", "orderId", "timeInForce", "limitPrice", "stopPrice", "expirationTimestamp", "stopLoss", "takeProfit", "channel", "relativeStopLoss", "relativeTakeProfit", "volume", "guaranteedStopLoss", "stake", "trailingStopLoss", "stopTriggerMethod", "stopLossTriggerMethod", "slippageInPoints", "desiredOpenTimestamp")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    IGNOREVALIDATION_FIELD_NUMBER: _ClassVar[int]
    TRADERID_FIELD_NUMBER: _ClassVar[int]
    ORDERID_FIELD_NUMBER: _ClassVar[int]
    TIMEINFORCE_FIELD_NUMBER: _ClassVar[int]
    LIMITPRICE_FIELD_NUMBER: _ClassVar[int]
    STOPPRICE_FIELD_NUMBER: _ClassVar[int]
    EXPIRATIONTIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    STOPLOSS_FIELD_NUMBER: _ClassVar[int]
    TAKEPROFIT_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_FIELD_NUMBER: _ClassVar[int]
    RELATIVESTOPLOSS_FIELD_NUMBER: _ClassVar[int]
    RELATIVETAKEPROFIT_FIELD_NUMBER: _ClassVar[int]
    VOLUME_FIELD_NUMBER: _ClassVar[int]
    GUARANTEEDSTOPLOSS_FIELD_NUMBER: _ClassVar[int]
    STAKE_FIELD_NUMBER: _ClassVar[int]
    TRAILINGSTOPLOSS_FIELD_NUMBER: _ClassVar[int]
    STOPTRIGGERMETHOD_FIELD_NUMBER: _ClassVar[int]
    STOPLOSSTRIGGERMETHOD_FIELD_NUMBER: _ClassVar[int]
    SLIPPAGEINPOINTS_FIELD_NUMBER: _ClassVar[int]
    DESIREDOPENTIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    ignoreValidation: bool
    traderId: int
    orderId: int
    timeInForce: _CSModelMessages_External_pb2.ProtoTimeInForce
    limitPrice: float
    stopPrice: float
    expirationTimestamp: int
    stopLoss: float
    takeProfit: float
    channel: str
    relativeStopLoss: int
    relativeTakeProfit: int
    volume: int
    guaranteedStopLoss: bool
    stake: int
    trailingStopLoss: bool
    stopTriggerMethod: _CSModelMessages_External_pb2.ProtoOrderTriggerMethod
    stopLossTriggerMethod: _CSModelMessages_External_pb2.ProtoOrderTriggerMethod
    slippageInPoints: int
    desiredOpenTimestamp: int
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., ignoreValidation: bool = ..., traderId: _Optional[int] = ..., orderId: _Optional[int] = ..., timeInForce: _Optional[_Union[_CSModelMessages_External_pb2.ProtoTimeInForce, str]] = ..., limitPrice: _Optional[float] = ..., stopPrice: _Optional[float] = ..., expirationTimestamp: _Optional[int] = ..., stopLoss: _Optional[float] = ..., takeProfit: _Optional[float] = ..., channel: _Optional[str] = ..., relativeStopLoss: _Optional[int] = ..., relativeTakeProfit: _Optional[int] = ..., volume: _Optional[int] = ..., guaranteedStopLoss: bool = ..., stake: _Optional[int] = ..., trailingStopLoss: bool = ..., stopTriggerMethod: _Optional[_Union[_CSModelMessages_External_pb2.ProtoOrderTriggerMethod, str]] = ..., stopLossTriggerMethod: _Optional[_Union[_CSModelMessages_External_pb2.ProtoOrderTriggerMethod, str]] = ..., slippageInPoints: _Optional[int] = ..., desiredOpenTimestamp: _Optional[int] = ...) -> None: ...

class ProtoDealerCancelOrderReq(_message.Message):
    __slots__ = ("payloadType", "ignoreValidation", "traderId", "orderId")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    IGNOREVALIDATION_FIELD_NUMBER: _ClassVar[int]
    TRADERID_FIELD_NUMBER: _ClassVar[int]
    ORDERID_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    ignoreValidation: bool
    traderId: int
    orderId: int
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., ignoreValidation: bool = ..., traderId: _Optional[int] = ..., orderId: _Optional[int] = ...) -> None: ...

class ProtoDealerAmendPositionReq(_message.Message):
    __slots__ = ("payloadType", "ignoreValidation", "traderId", "positionId", "stopLoss", "takeProfit", "channel", "guaranteedStopLoss", "trailingStopLoss", "stopLossTriggerMethod")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    IGNOREVALIDATION_FIELD_NUMBER: _ClassVar[int]
    TRADERID_FIELD_NUMBER: _ClassVar[int]
    POSITIONID_FIELD_NUMBER: _ClassVar[int]
    STOPLOSS_FIELD_NUMBER: _ClassVar[int]
    TAKEPROFIT_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_FIELD_NUMBER: _ClassVar[int]
    GUARANTEEDSTOPLOSS_FIELD_NUMBER: _ClassVar[int]
    TRAILINGSTOPLOSS_FIELD_NUMBER: _ClassVar[int]
    STOPLOSSTRIGGERMETHOD_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    ignoreValidation: bool
    traderId: int
    positionId: int
    stopLoss: float
    takeProfit: float
    channel: str
    guaranteedStopLoss: bool
    trailingStopLoss: bool
    stopLossTriggerMethod: _CSModelMessages_External_pb2.ProtoOrderTriggerMethod
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., ignoreValidation: bool = ..., traderId: _Optional[int] = ..., positionId: _Optional[int] = ..., stopLoss: _Optional[float] = ..., takeProfit: _Optional[float] = ..., channel: _Optional[str] = ..., guaranteedStopLoss: bool = ..., trailingStopLoss: bool = ..., stopLossTriggerMethod: _Optional[_Union[_CSModelMessages_External_pb2.ProtoOrderTriggerMethod, str]] = ...) -> None: ...

class ProtoDealerClosePositionReq(_message.Message):
    __slots__ = ("payloadType", "ignoreValidation", "traderId", "positionId", "volume", "stake", "channel", "desiredVWAP")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    IGNOREVALIDATION_FIELD_NUMBER: _ClassVar[int]
    TRADERID_FIELD_NUMBER: _ClassVar[int]
    POSITIONID_FIELD_NUMBER: _ClassVar[int]
    VOLUME_FIELD_NUMBER: _ClassVar[int]
    STAKE_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_FIELD_NUMBER: _ClassVar[int]
    DESIREDVWAP_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    ignoreValidation: bool
    traderId: int
    positionId: int
    volume: int
    stake: int
    channel: str
    desiredVWAP: float
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., ignoreValidation: bool = ..., traderId: _Optional[int] = ..., positionId: _Optional[int] = ..., volume: _Optional[int] = ..., stake: _Optional[int] = ..., channel: _Optional[str] = ..., desiredVWAP: _Optional[float] = ...) -> None: ...

class ProtoAssetClassChangedEvent(_message.Message):
    __slots__ = ("payloadType", "assetClass", "operation")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    ASSETCLASS_FIELD_NUMBER: _ClassVar[int]
    OPERATION_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    assetClass: _CSModelMessages_External_pb2.ProtoAssetClass
    operation: _CSModelMessages_External_pb2.ProtoCrudOperation
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., assetClass: _Optional[_Union[_CSModelMessages_External_pb2.ProtoAssetClass, _Mapping]] = ..., operation: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCrudOperation, str]] = ...) -> None: ...

class ProtoAssetClassDeletedEvent(_message.Message):
    __slots__ = ("payloadType", "assetClassId")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    ASSETCLASSID_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    assetClassId: int
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., assetClassId: _Optional[int] = ...) -> None: ...

class ProtoSymbolCategoryChangedEvent(_message.Message):
    __slots__ = ("payloadType", "symbolCategory", "operation")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    SYMBOLCATEGORY_FIELD_NUMBER: _ClassVar[int]
    OPERATION_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    symbolCategory: _CSModelMessages_External_pb2.ProtoSymbolCategory
    operation: _CSModelMessages_External_pb2.ProtoCrudOperation
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., symbolCategory: _Optional[_Union[_CSModelMessages_External_pb2.ProtoSymbolCategory, _Mapping]] = ..., operation: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCrudOperation, str]] = ...) -> None: ...

class ProtoSymbolCategoryDeletedEvent(_message.Message):
    __slots__ = ("payloadType", "symbolCategoryId")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    SYMBOLCATEGORYID_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    symbolCategoryId: int
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., symbolCategoryId: _Optional[int] = ...) -> None: ...

class ProtoGetOrderActionIPReq(_message.Message):
    __slots__ = ("payloadType", "orderId")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    ORDERID_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    orderId: int
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., orderId: _Optional[int] = ...) -> None: ...

class ProtoGetOrderActionIPRes(_message.Message):
    __slots__ = ("payloadType", "actionIP")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    ACTIONIP_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    actionIP: _containers.RepeatedCompositeFieldContainer[_CSModelMessages_External_pb2.ProtoOrderActionIP]
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., actionIP: _Optional[_Iterable[_Union[_CSModelMessages_External_pb2.ProtoOrderActionIP, _Mapping]]] = ...) -> None: ...

class ProtoForceClosePositionReq(_message.Message):
    __slots__ = ("payloadType", "positionId", "desiredVWAP", "comment", "channel")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    POSITIONID_FIELD_NUMBER: _ClassVar[int]
    DESIREDVWAP_FIELD_NUMBER: _ClassVar[int]
    COMMENT_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    positionId: int
    desiredVWAP: float
    comment: str
    channel: str
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., positionId: _Optional[int] = ..., desiredVWAP: _Optional[float] = ..., comment: _Optional[str] = ..., channel: _Optional[str] = ...) -> None: ...

class ProtoForceOpenPositionReq(_message.Message):
    __slots__ = ("payloadType", "traderId", "symbolId", "tradeSide", "volume", "desiredVWAP", "unrealizedSwaps", "usedMargin", "comment", "channel", "stopLoss", "chargeCommission", "newWay")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    TRADERID_FIELD_NUMBER: _ClassVar[int]
    SYMBOLID_FIELD_NUMBER: _ClassVar[int]
    TRADESIDE_FIELD_NUMBER: _ClassVar[int]
    VOLUME_FIELD_NUMBER: _ClassVar[int]
    DESIREDVWAP_FIELD_NUMBER: _ClassVar[int]
    UNREALIZEDSWAPS_FIELD_NUMBER: _ClassVar[int]
    USEDMARGIN_FIELD_NUMBER: _ClassVar[int]
    COMMENT_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_FIELD_NUMBER: _ClassVar[int]
    STOPLOSS_FIELD_NUMBER: _ClassVar[int]
    CHARGECOMMISSION_FIELD_NUMBER: _ClassVar[int]
    NEWWAY_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    traderId: int
    symbolId: int
    tradeSide: _CSModelMessages_External_pb2.ProtoTradeSide
    volume: int
    desiredVWAP: float
    unrealizedSwaps: int
    usedMargin: int
    comment: str
    channel: str
    stopLoss: float
    chargeCommission: bool
    newWay: bool
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., traderId: _Optional[int] = ..., symbolId: _Optional[int] = ..., tradeSide: _Optional[_Union[_CSModelMessages_External_pb2.ProtoTradeSide, str]] = ..., volume: _Optional[int] = ..., desiredVWAP: _Optional[float] = ..., unrealizedSwaps: _Optional[int] = ..., usedMargin: _Optional[int] = ..., comment: _Optional[str] = ..., channel: _Optional[str] = ..., stopLoss: _Optional[float] = ..., chargeCommission: bool = ..., newWay: bool = ...) -> None: ...

class ProtoManagerBalanceTransferReq(_message.Message):
    __slots__ = ("payloadType", "fromTraderId", "toTraderId", "amount", "conversionRate", "newWay", "commentForFromTrader", "commentForToTrader")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    FROMTRADERID_FIELD_NUMBER: _ClassVar[int]
    TOTRADERID_FIELD_NUMBER: _ClassVar[int]
    AMOUNT_FIELD_NUMBER: _ClassVar[int]
    CONVERSIONRATE_FIELD_NUMBER: _ClassVar[int]
    NEWWAY_FIELD_NUMBER: _ClassVar[int]
    COMMENTFORFROMTRADER_FIELD_NUMBER: _ClassVar[int]
    COMMENTFORTOTRADER_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    fromTraderId: int
    toTraderId: int
    amount: int
    conversionRate: float
    newWay: bool
    commentForFromTrader: str
    commentForToTrader: str
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., fromTraderId: _Optional[int] = ..., toTraderId: _Optional[int] = ..., amount: _Optional[int] = ..., conversionRate: _Optional[float] = ..., newWay: bool = ..., commentForFromTrader: _Optional[str] = ..., commentForToTrader: _Optional[str] = ...) -> None: ...

class ProtoManagerBalanceTransferRes(_message.Message):
    __slots__ = ("payloadType", "depositedAmount", "moneyDigits")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    DEPOSITEDAMOUNT_FIELD_NUMBER: _ClassVar[int]
    MONEYDIGITS_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    depositedAmount: int
    moneyDigits: int
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., depositedAmount: _Optional[int] = ..., moneyDigits: _Optional[int] = ...) -> None: ...

class ProtoCrudScheduleProfileReq(_message.Message):
    __slots__ = ("payloadType", "operation", "scheduleProfile")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    OPERATION_FIELD_NUMBER: _ClassVar[int]
    SCHEDULEPROFILE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    operation: _CSModelMessages_External_pb2.ProtoCrudOperation
    scheduleProfile: _CSModelMessages_External_pb2.ProtoScheduleProfile
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., operation: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCrudOperation, str]] = ..., scheduleProfile: _Optional[_Union[_CSModelMessages_External_pb2.ProtoScheduleProfile, _Mapping]] = ...) -> None: ...

class ProtoCrudScheduleProfileRes(_message.Message):
    __slots__ = ("payloadType", "operation", "scheduleProfileId")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    OPERATION_FIELD_NUMBER: _ClassVar[int]
    SCHEDULEPROFILEID_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    operation: _CSModelMessages_External_pb2.ProtoCrudOperation
    scheduleProfileId: int
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., operation: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCrudOperation, str]] = ..., scheduleProfileId: _Optional[int] = ...) -> None: ...

class ProtoScheduleProfileChangedEvent(_message.Message):
    __slots__ = ("payloadType", "operation", "scheduleProfile")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    OPERATION_FIELD_NUMBER: _ClassVar[int]
    SCHEDULEPROFILE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    operation: _CSModelMessages_External_pb2.ProtoCrudOperation
    scheduleProfile: _CSModelMessages_External_pb2.ProtoScheduleProfile
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., operation: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCrudOperation, str]] = ..., scheduleProfile: _Optional[_Union[_CSModelMessages_External_pb2.ProtoScheduleProfile, _Mapping]] = ...) -> None: ...

class ProtoScheduleProfileListReq(_message.Message):
    __slots__ = ("payloadType",)
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ...) -> None: ...

class ProtoScheduleProfileListRes(_message.Message):
    __slots__ = ("payloadType", "scheduleProfile")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    SCHEDULEPROFILE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    scheduleProfile: _containers.RepeatedCompositeFieldContainer[_CSModelMessages_External_pb2.ProtoScheduleProfile]
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., scheduleProfile: _Optional[_Iterable[_Union[_CSModelMessages_External_pb2.ProtoScheduleProfile, _Mapping]]] = ...) -> None: ...

class ProtoCrudCommissionProfileReq(_message.Message):
    __slots__ = ("payloadType", "operation", "commissionProfile")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    OPERATION_FIELD_NUMBER: _ClassVar[int]
    COMMISSIONPROFILE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    operation: _CSModelMessages_External_pb2.ProtoCrudOperation
    commissionProfile: _CSModelMessages_External_pb2.ProtoCommissionProfile
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., operation: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCrudOperation, str]] = ..., commissionProfile: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCommissionProfile, _Mapping]] = ...) -> None: ...

class ProtoCrudCommissionProfileRes(_message.Message):
    __slots__ = ("payloadType", "operation", "commissionProfileId")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    OPERATION_FIELD_NUMBER: _ClassVar[int]
    COMMISSIONPROFILEID_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    operation: _CSModelMessages_External_pb2.ProtoCrudOperation
    commissionProfileId: int
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., operation: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCrudOperation, str]] = ..., commissionProfileId: _Optional[int] = ...) -> None: ...

class ProtoCommissionProfileChangedEvent(_message.Message):
    __slots__ = ("payloadType", "operation", "commissionProfile")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    OPERATION_FIELD_NUMBER: _ClassVar[int]
    COMMISSIONPROFILE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    operation: _CSModelMessages_External_pb2.ProtoCrudOperation
    commissionProfile: _CSModelMessages_External_pb2.ProtoCommissionProfile
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., operation: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCrudOperation, str]] = ..., commissionProfile: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCommissionProfile, _Mapping]] = ...) -> None: ...

class ProtoCommissionProfileListReq(_message.Message):
    __slots__ = ("payloadType",)
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ...) -> None: ...

class ProtoCommissionProfileListRes(_message.Message):
    __slots__ = ("payloadType", "commissionProfile")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    COMMISSIONPROFILE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    commissionProfile: _containers.RepeatedCompositeFieldContainer[_CSModelMessages_External_pb2.ProtoCommissionProfile]
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., commissionProfile: _Optional[_Iterable[_Union[_CSModelMessages_External_pb2.ProtoCommissionProfile, _Mapping]]] = ...) -> None: ...

class ProtoCrudVolumeProfileReq(_message.Message):
    __slots__ = ("payloadType", "operation", "volumeProfile")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    OPERATION_FIELD_NUMBER: _ClassVar[int]
    VOLUMEPROFILE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    operation: _CSModelMessages_External_pb2.ProtoCrudOperation
    volumeProfile: _CSModelMessages_External_pb2.ProtoVolumeProfile
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., operation: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCrudOperation, str]] = ..., volumeProfile: _Optional[_Union[_CSModelMessages_External_pb2.ProtoVolumeProfile, _Mapping]] = ...) -> None: ...

class ProtoCrudVolumeProfileRes(_message.Message):
    __slots__ = ("payloadType", "operation", "volumeProfileId")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    OPERATION_FIELD_NUMBER: _ClassVar[int]
    VOLUMEPROFILEID_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    operation: _CSModelMessages_External_pb2.ProtoCrudOperation
    volumeProfileId: int
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., operation: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCrudOperation, str]] = ..., volumeProfileId: _Optional[int] = ...) -> None: ...

class ProtoVolumeProfileChangedEvent(_message.Message):
    __slots__ = ("payloadType", "operation", "volumeProfile")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    OPERATION_FIELD_NUMBER: _ClassVar[int]
    VOLUMEPROFILE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    operation: _CSModelMessages_External_pb2.ProtoCrudOperation
    volumeProfile: _CSModelMessages_External_pb2.ProtoVolumeProfile
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., operation: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCrudOperation, str]] = ..., volumeProfile: _Optional[_Union[_CSModelMessages_External_pb2.ProtoVolumeProfile, _Mapping]] = ...) -> None: ...

class ProtoVolumeProfileListReq(_message.Message):
    __slots__ = ("payloadType",)
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ...) -> None: ...

class ProtoVolumeProfileListRes(_message.Message):
    __slots__ = ("payloadType", "volumeProfile")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    VOLUMEPROFILE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    volumeProfile: _containers.RepeatedCompositeFieldContainer[_CSModelMessages_External_pb2.ProtoVolumeProfile]
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., volumeProfile: _Optional[_Iterable[_Union[_CSModelMessages_External_pb2.ProtoVolumeProfile, _Mapping]]] = ...) -> None: ...

class ProtoCrudExecutionProfileReq(_message.Message):
    __slots__ = ("payloadType", "operation", "executionProfile")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    OPERATION_FIELD_NUMBER: _ClassVar[int]
    EXECUTIONPROFILE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    operation: _CSModelMessages_External_pb2.ProtoCrudOperation
    executionProfile: _CSModelMessages_External_pb2.ProtoExecutionProfile
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., operation: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCrudOperation, str]] = ..., executionProfile: _Optional[_Union[_CSModelMessages_External_pb2.ProtoExecutionProfile, _Mapping]] = ...) -> None: ...

class ProtoCrudExecutionProfileRes(_message.Message):
    __slots__ = ("payloadType", "operation", "executionProfileId")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    OPERATION_FIELD_NUMBER: _ClassVar[int]
    EXECUTIONPROFILEID_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    operation: _CSModelMessages_External_pb2.ProtoCrudOperation
    executionProfileId: int
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., operation: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCrudOperation, str]] = ..., executionProfileId: _Optional[int] = ...) -> None: ...

class ProtoExecutionProfileChangedEvent(_message.Message):
    __slots__ = ("payloadType", "operation", "executionProfile")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    OPERATION_FIELD_NUMBER: _ClassVar[int]
    EXECUTIONPROFILE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    operation: _CSModelMessages_External_pb2.ProtoCrudOperation
    executionProfile: _CSModelMessages_External_pb2.ProtoExecutionProfile
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., operation: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCrudOperation, str]] = ..., executionProfile: _Optional[_Union[_CSModelMessages_External_pb2.ProtoExecutionProfile, _Mapping]] = ...) -> None: ...

class ProtoExecutionProfileListReq(_message.Message):
    __slots__ = ("payloadType",)
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ...) -> None: ...

class ProtoExecutionProfileListRes(_message.Message):
    __slots__ = ("payloadType", "executionProfile")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    EXECUTIONPROFILE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    executionProfile: _containers.RepeatedCompositeFieldContainer[_CSModelMessages_External_pb2.ProtoExecutionProfile]
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., executionProfile: _Optional[_Iterable[_Union[_CSModelMessages_External_pb2.ProtoExecutionProfile, _Mapping]]] = ...) -> None: ...

class ProtoCrudProtectionProfileReq(_message.Message):
    __slots__ = ("payloadType", "operation", "protectionProfile")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    OPERATION_FIELD_NUMBER: _ClassVar[int]
    PROTECTIONPROFILE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    operation: _CSModelMessages_External_pb2.ProtoCrudOperation
    protectionProfile: _CSModelMessages_External_pb2.ProtoProtectionProfile
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., operation: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCrudOperation, str]] = ..., protectionProfile: _Optional[_Union[_CSModelMessages_External_pb2.ProtoProtectionProfile, _Mapping]] = ...) -> None: ...

class ProtoCrudProtectionProfileRes(_message.Message):
    __slots__ = ("payloadType", "operation", "protectionProfileId")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    OPERATION_FIELD_NUMBER: _ClassVar[int]
    PROTECTIONPROFILEID_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    operation: _CSModelMessages_External_pb2.ProtoCrudOperation
    protectionProfileId: int
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., operation: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCrudOperation, str]] = ..., protectionProfileId: _Optional[int] = ...) -> None: ...

class ProtoProtectionProfileChangedEvent(_message.Message):
    __slots__ = ("payloadType", "operation", "protectionProfile")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    OPERATION_FIELD_NUMBER: _ClassVar[int]
    PROTECTIONPROFILE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    operation: _CSModelMessages_External_pb2.ProtoCrudOperation
    protectionProfile: _CSModelMessages_External_pb2.ProtoProtectionProfile
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., operation: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCrudOperation, str]] = ..., protectionProfile: _Optional[_Union[_CSModelMessages_External_pb2.ProtoProtectionProfile, _Mapping]] = ...) -> None: ...

class ProtoProtectionProfileListReq(_message.Message):
    __slots__ = ("payloadType",)
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ...) -> None: ...

class ProtoProtectionProfileListRes(_message.Message):
    __slots__ = ("payloadType", "protectionProfile")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    PROTECTIONPROFILE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    protectionProfile: _containers.RepeatedCompositeFieldContainer[_CSModelMessages_External_pb2.ProtoProtectionProfile]
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., protectionProfile: _Optional[_Iterable[_Union[_CSModelMessages_External_pb2.ProtoProtectionProfile, _Mapping]]] = ...) -> None: ...

class ProtoCrudSwapFreeProfileReq(_message.Message):
    __slots__ = ("payloadType", "operation", "swapFreeProfile")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    OPERATION_FIELD_NUMBER: _ClassVar[int]
    SWAPFREEPROFILE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    operation: _CSModelMessages_External_pb2.ProtoCrudOperation
    swapFreeProfile: _CSModelMessages_External_pb2.ProtoSwapFreeProfile
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., operation: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCrudOperation, str]] = ..., swapFreeProfile: _Optional[_Union[_CSModelMessages_External_pb2.ProtoSwapFreeProfile, _Mapping]] = ...) -> None: ...

class ProtoCrudSwapFreeProfileRes(_message.Message):
    __slots__ = ("payloadType", "operation", "swapFreeProfileId")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    OPERATION_FIELD_NUMBER: _ClassVar[int]
    SWAPFREEPROFILEID_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    operation: _CSModelMessages_External_pb2.ProtoCrudOperation
    swapFreeProfileId: int
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., operation: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCrudOperation, str]] = ..., swapFreeProfileId: _Optional[int] = ...) -> None: ...

class ProtoSwapFreeProfileChangedEvent(_message.Message):
    __slots__ = ("payloadType", "operation", "swapFreeProfile")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    OPERATION_FIELD_NUMBER: _ClassVar[int]
    SWAPFREEPROFILE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    operation: _CSModelMessages_External_pb2.ProtoCrudOperation
    swapFreeProfile: _CSModelMessages_External_pb2.ProtoSwapFreeProfile
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., operation: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCrudOperation, str]] = ..., swapFreeProfile: _Optional[_Union[_CSModelMessages_External_pb2.ProtoSwapFreeProfile, _Mapping]] = ...) -> None: ...

class ProtoSwapFreeProfileListReq(_message.Message):
    __slots__ = ("payloadType",)
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ...) -> None: ...

class ProtoSwapFreeProfileListRes(_message.Message):
    __slots__ = ("payloadType", "swapFreeProfile")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    SWAPFREEPROFILE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    swapFreeProfile: _containers.RepeatedCompositeFieldContainer[_CSModelMessages_External_pb2.ProtoSwapFreeProfile]
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., swapFreeProfile: _Optional[_Iterable[_Union[_CSModelMessages_External_pb2.ProtoSwapFreeProfile, _Mapping]]] = ...) -> None: ...

class ProtoCrudHolidayReq(_message.Message):
    __slots__ = ("payloadType", "operation", "holiday")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    OPERATION_FIELD_NUMBER: _ClassVar[int]
    HOLIDAY_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    operation: _CSModelMessages_External_pb2.ProtoCrudOperation
    holiday: _CSModelMessages_External_pb2.ProtoHoliday
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., operation: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCrudOperation, str]] = ..., holiday: _Optional[_Union[_CSModelMessages_External_pb2.ProtoHoliday, _Mapping]] = ...) -> None: ...

class ProtoCrudHolidayRes(_message.Message):
    __slots__ = ("payloadType", "operation", "holidayId")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    OPERATION_FIELD_NUMBER: _ClassVar[int]
    HOLIDAYID_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    operation: _CSModelMessages_External_pb2.ProtoCrudOperation
    holidayId: int
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., operation: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCrudOperation, str]] = ..., holidayId: _Optional[int] = ...) -> None: ...

class ProtoHolidayChangedEvent(_message.Message):
    __slots__ = ("payloadType", "operation", "holiday")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    OPERATION_FIELD_NUMBER: _ClassVar[int]
    HOLIDAY_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    operation: _CSModelMessages_External_pb2.ProtoCrudOperation
    holiday: _CSModelMessages_External_pb2.ProtoHoliday
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., operation: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCrudOperation, str]] = ..., holiday: _Optional[_Union[_CSModelMessages_External_pb2.ProtoHoliday, _Mapping]] = ...) -> None: ...

class ProtoHolidayListReq(_message.Message):
    __slots__ = ("payloadType",)
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ...) -> None: ...

class ProtoHolidayListRes(_message.Message):
    __slots__ = ("payloadType", "holiday")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    HOLIDAY_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    holiday: _containers.RepeatedCompositeFieldContainer[_CSModelMessages_External_pb2.ProtoHoliday]
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., holiday: _Optional[_Iterable[_Union[_CSModelMessages_External_pb2.ProtoHoliday, _Mapping]]] = ...) -> None: ...

class ProtoCrudHolidayProfileReq(_message.Message):
    __slots__ = ("payloadType", "operation", "holidayProfile")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    OPERATION_FIELD_NUMBER: _ClassVar[int]
    HOLIDAYPROFILE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    operation: _CSModelMessages_External_pb2.ProtoCrudOperation
    holidayProfile: _CSModelMessages_External_pb2.ProtoHolidayProfile
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., operation: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCrudOperation, str]] = ..., holidayProfile: _Optional[_Union[_CSModelMessages_External_pb2.ProtoHolidayProfile, _Mapping]] = ...) -> None: ...

class ProtoCrudHolidayProfileRes(_message.Message):
    __slots__ = ("payloadType", "operation", "holidayProfileId")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    OPERATION_FIELD_NUMBER: _ClassVar[int]
    HOLIDAYPROFILEID_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    operation: _CSModelMessages_External_pb2.ProtoCrudOperation
    holidayProfileId: int
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., operation: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCrudOperation, str]] = ..., holidayProfileId: _Optional[int] = ...) -> None: ...

class ProtoHolidayProfileChangedEvent(_message.Message):
    __slots__ = ("payloadType", "operation", "holidayProfile")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    OPERATION_FIELD_NUMBER: _ClassVar[int]
    HOLIDAYPROFILE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    operation: _CSModelMessages_External_pb2.ProtoCrudOperation
    holidayProfile: _CSModelMessages_External_pb2.ProtoHolidayProfile
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., operation: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCrudOperation, str]] = ..., holidayProfile: _Optional[_Union[_CSModelMessages_External_pb2.ProtoHolidayProfile, _Mapping]] = ...) -> None: ...

class ProtoHolidayProfileListReq(_message.Message):
    __slots__ = ("payloadType",)
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ...) -> None: ...

class ProtoHolidayProfileListRes(_message.Message):
    __slots__ = ("payloadType", "holidayProfile")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    HOLIDAYPROFILE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    holidayProfile: _containers.RepeatedCompositeFieldContainer[_CSModelMessages_External_pb2.ProtoHolidayProfile]
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., holidayProfile: _Optional[_Iterable[_Union[_CSModelMessages_External_pb2.ProtoHolidayProfile, _Mapping]]] = ...) -> None: ...

class ProtoLiquidityFeedSymbolListReq(_message.Message):
    __slots__ = ("payloadType",)
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ...) -> None: ...

class ProtoLiquidityFeedSymbolListRes(_message.Message):
    __slots__ = ("payloadType", "liquidityFeedSymbol")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    LIQUIDITYFEEDSYMBOL_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    liquidityFeedSymbol: _containers.RepeatedCompositeFieldContainer[_CSModelMessages_External_pb2.ProtoLiquidityFeedSymbol]
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., liquidityFeedSymbol: _Optional[_Iterable[_Union[_CSModelMessages_External_pb2.ProtoLiquidityFeedSymbol, _Mapping]]] = ...) -> None: ...

class ProtoCreateSymbolReq(_message.Message):
    __slots__ = ("payloadType", "name", "digits", "pipPosition", "description", "measurementUnits", "tradingMode", "lotSize", "symbolCategoryId", "baseAssetId", "quoteAssetId", "defaultVolumeProfileId", "defaultCommissionProfileId", "defaultExecutionProfileId", "defaultLeverageId", "defaultProtectionProfileId", "defaultSwapFreeProfileId", "defaultGSLScheduleId", "scheduleProfileId", "priceLiquidityFeedId", "tradeLiquidityFeedId", "holidayProfileId", "futuresSettings", "defaultTradeNotificationProfileId", "bidMarkUp", "askMarkUp", "defaultSwapLong", "defaultSwapShort", "defaultSwapTime", "defaultSwapPeriod", "defaultSkipSWAPPeriods", "defaultChargeSwapAtWeekends", "defaultSwapRollover3Days")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    DIGITS_FIELD_NUMBER: _ClassVar[int]
    PIPPOSITION_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    MEASUREMENTUNITS_FIELD_NUMBER: _ClassVar[int]
    TRADINGMODE_FIELD_NUMBER: _ClassVar[int]
    LOTSIZE_FIELD_NUMBER: _ClassVar[int]
    SYMBOLCATEGORYID_FIELD_NUMBER: _ClassVar[int]
    BASEASSETID_FIELD_NUMBER: _ClassVar[int]
    QUOTEASSETID_FIELD_NUMBER: _ClassVar[int]
    DEFAULTVOLUMEPROFILEID_FIELD_NUMBER: _ClassVar[int]
    DEFAULTCOMMISSIONPROFILEID_FIELD_NUMBER: _ClassVar[int]
    DEFAULTEXECUTIONPROFILEID_FIELD_NUMBER: _ClassVar[int]
    DEFAULTLEVERAGEID_FIELD_NUMBER: _ClassVar[int]
    DEFAULTPROTECTIONPROFILEID_FIELD_NUMBER: _ClassVar[int]
    DEFAULTSWAPFREEPROFILEID_FIELD_NUMBER: _ClassVar[int]
    DEFAULTGSLSCHEDULEID_FIELD_NUMBER: _ClassVar[int]
    SCHEDULEPROFILEID_FIELD_NUMBER: _ClassVar[int]
    PRICELIQUIDITYFEEDID_FIELD_NUMBER: _ClassVar[int]
    TRADELIQUIDITYFEEDID_FIELD_NUMBER: _ClassVar[int]
    HOLIDAYPROFILEID_FIELD_NUMBER: _ClassVar[int]
    FUTURESSETTINGS_FIELD_NUMBER: _ClassVar[int]
    DEFAULTTRADENOTIFICATIONPROFILEID_FIELD_NUMBER: _ClassVar[int]
    BIDMARKUP_FIELD_NUMBER: _ClassVar[int]
    ASKMARKUP_FIELD_NUMBER: _ClassVar[int]
    DEFAULTSWAPLONG_FIELD_NUMBER: _ClassVar[int]
    DEFAULTSWAPSHORT_FIELD_NUMBER: _ClassVar[int]
    DEFAULTSWAPTIME_FIELD_NUMBER: _ClassVar[int]
    DEFAULTSWAPPERIOD_FIELD_NUMBER: _ClassVar[int]
    DEFAULTSKIPSWAPPERIODS_FIELD_NUMBER: _ClassVar[int]
    DEFAULTCHARGESWAPATWEEKENDS_FIELD_NUMBER: _ClassVar[int]
    DEFAULTSWAPROLLOVER3DAYS_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    name: str
    digits: int
    pipPosition: int
    description: str
    measurementUnits: str
    tradingMode: _CSModelMessages_External_pb2.ProtoTradingMode
    lotSize: int
    symbolCategoryId: int
    baseAssetId: int
    quoteAssetId: int
    defaultVolumeProfileId: int
    defaultCommissionProfileId: int
    defaultExecutionProfileId: int
    defaultLeverageId: int
    defaultProtectionProfileId: int
    defaultSwapFreeProfileId: int
    defaultGSLScheduleId: int
    scheduleProfileId: int
    priceLiquidityFeedId: int
    tradeLiquidityFeedId: int
    holidayProfileId: int
    futuresSettings: _CSModelMessages_External_pb2.ProtoFuturesSettings
    defaultTradeNotificationProfileId: int
    bidMarkUp: int
    askMarkUp: int
    defaultSwapLong: float
    defaultSwapShort: float
    defaultSwapTime: int
    defaultSwapPeriod: int
    defaultSkipSWAPPeriods: int
    defaultChargeSwapAtWeekends: bool
    defaultSwapRollover3Days: _CSModelMessages_External_pb2.ProtoDayOfWeek
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., name: _Optional[str] = ..., digits: _Optional[int] = ..., pipPosition: _Optional[int] = ..., description: _Optional[str] = ..., measurementUnits: _Optional[str] = ..., tradingMode: _Optional[_Union[_CSModelMessages_External_pb2.ProtoTradingMode, str]] = ..., lotSize: _Optional[int] = ..., symbolCategoryId: _Optional[int] = ..., baseAssetId: _Optional[int] = ..., quoteAssetId: _Optional[int] = ..., defaultVolumeProfileId: _Optional[int] = ..., defaultCommissionProfileId: _Optional[int] = ..., defaultExecutionProfileId: _Optional[int] = ..., defaultLeverageId: _Optional[int] = ..., defaultProtectionProfileId: _Optional[int] = ..., defaultSwapFreeProfileId: _Optional[int] = ..., defaultGSLScheduleId: _Optional[int] = ..., scheduleProfileId: _Optional[int] = ..., priceLiquidityFeedId: _Optional[int] = ..., tradeLiquidityFeedId: _Optional[int] = ..., holidayProfileId: _Optional[int] = ..., futuresSettings: _Optional[_Union[_CSModelMessages_External_pb2.ProtoFuturesSettings, _Mapping]] = ..., defaultTradeNotificationProfileId: _Optional[int] = ..., bidMarkUp: _Optional[int] = ..., askMarkUp: _Optional[int] = ..., defaultSwapLong: _Optional[float] = ..., defaultSwapShort: _Optional[float] = ..., defaultSwapTime: _Optional[int] = ..., defaultSwapPeriod: _Optional[int] = ..., defaultSkipSWAPPeriods: _Optional[int] = ..., defaultChargeSwapAtWeekends: bool = ..., defaultSwapRollover3Days: _Optional[_Union[_CSModelMessages_External_pb2.ProtoDayOfWeek, str]] = ...) -> None: ...

class ProtoCreateSymbolRes(_message.Message):
    __slots__ = ("payloadType", "symbolId")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    SYMBOLID_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    symbolId: int
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., symbolId: _Optional[int] = ...) -> None: ...

class ProtoSymbolArchivedEvent(_message.Message):
    __slots__ = ("payloadType", "symbolId")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    SYMBOLID_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    symbolId: int
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., symbolId: _Optional[int] = ...) -> None: ...

class ProtoSymbolRestoredEvent(_message.Message):
    __slots__ = ("payloadType", "symbol")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    SYMBOL_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    symbol: _CSModelMessages_External_pb2.ProtoManagerSymbol
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., symbol: _Optional[_Union[_CSModelMessages_External_pb2.ProtoManagerSymbol, _Mapping]] = ...) -> None: ...

class ProtoLightSwapAndDividendProfileListReq(_message.Message):
    __slots__ = ("payloadType",)
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ...) -> None: ...

class ProtoLightSwapAndDividendProfileListRes(_message.Message):
    __slots__ = ("payloadType", "swapAndDividendProfile")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    SWAPANDDIVIDENDPROFILE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    swapAndDividendProfile: _containers.RepeatedCompositeFieldContainer[_CSModelMessages_External_pb2.ProtoLightSwapAndDividendProfile]
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., swapAndDividendProfile: _Optional[_Iterable[_Union[_CSModelMessages_External_pb2.ProtoLightSwapAndDividendProfile, _Mapping]]] = ...) -> None: ...

class ProtoSwapAndDividendProfileByIdReq(_message.Message):
    __slots__ = ("payloadType", "swapAndDividendProfileId")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    SWAPANDDIVIDENDPROFILEID_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    swapAndDividendProfileId: int
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., swapAndDividendProfileId: _Optional[int] = ...) -> None: ...

class ProtoSwapAndDividendProfileByIdRes(_message.Message):
    __slots__ = ("payloadType", "swapAndDividendProfile")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    SWAPANDDIVIDENDPROFILE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    swapAndDividendProfile: _CSModelMessages_External_pb2.ProtoSwapAndDividendProfile
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., swapAndDividendProfile: _Optional[_Union[_CSModelMessages_External_pb2.ProtoSwapAndDividendProfile, _Mapping]] = ...) -> None: ...

class ProtoManagerByIdReq(_message.Message):
    __slots__ = ("payloadType", "managerId")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    MANAGERID_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    managerId: int
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., managerId: _Optional[int] = ...) -> None: ...

class ProtoManagerByIdRes(_message.Message):
    __slots__ = ("payloadType", "manager")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    MANAGER_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    manager: _CSModelMessages_External_pb2.ProtoManager
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., manager: _Optional[_Union[_CSModelMessages_External_pb2.ProtoManager, _Mapping]] = ...) -> None: ...

class ProtoCrudTradeNotificationProfileReq(_message.Message):
    __slots__ = ("payloadType", "operation", "tradeNotificationProfile")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    OPERATION_FIELD_NUMBER: _ClassVar[int]
    TRADENOTIFICATIONPROFILE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    operation: _CSModelMessages_External_pb2.ProtoCrudOperation
    tradeNotificationProfile: _CSModelMessages_External_pb2.ProtoTradeNotificationProfile
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., operation: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCrudOperation, str]] = ..., tradeNotificationProfile: _Optional[_Union[_CSModelMessages_External_pb2.ProtoTradeNotificationProfile, _Mapping]] = ...) -> None: ...

class ProtoCrudTradeNotificationProfileRes(_message.Message):
    __slots__ = ("payloadType", "operation", "tradeNotificationProfileId")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    OPERATION_FIELD_NUMBER: _ClassVar[int]
    TRADENOTIFICATIONPROFILEID_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    operation: _CSModelMessages_External_pb2.ProtoCrudOperation
    tradeNotificationProfileId: int
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., operation: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCrudOperation, str]] = ..., tradeNotificationProfileId: _Optional[int] = ...) -> None: ...

class ProtoTradeNotificationProfileChangedEvent(_message.Message):
    __slots__ = ("payloadType", "operation", "tradeNotificationProfile")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    OPERATION_FIELD_NUMBER: _ClassVar[int]
    TRADENOTIFICATIONPROFILE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    operation: _CSModelMessages_External_pb2.ProtoCrudOperation
    tradeNotificationProfile: _CSModelMessages_External_pb2.ProtoTradeNotificationProfile
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., operation: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCrudOperation, str]] = ..., tradeNotificationProfile: _Optional[_Union[_CSModelMessages_External_pb2.ProtoTradeNotificationProfile, _Mapping]] = ...) -> None: ...

class ProtoTradeNotificationProfileListReq(_message.Message):
    __slots__ = ("payloadType",)
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ...) -> None: ...

class ProtoTradeNotificationProfileListRes(_message.Message):
    __slots__ = ("payloadType", "tradeNotificationProfile")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    TRADENOTIFICATIONPROFILE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    tradeNotificationProfile: _containers.RepeatedCompositeFieldContainer[_CSModelMessages_External_pb2.ProtoTradeNotificationProfile]
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., tradeNotificationProfile: _Optional[_Iterable[_Union[_CSModelMessages_External_pb2.ProtoTradeNotificationProfile, _Mapping]]] = ...) -> None: ...

class ProtoManagerLightTraderListReq(_message.Message):
    __slots__ = ("payloadType", "fromTimestamp", "toTimestamp", "groupId")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    FROMTIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    TOTIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    GROUPID_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    fromTimestamp: int
    toTimestamp: int
    groupId: int
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., fromTimestamp: _Optional[int] = ..., toTimestamp: _Optional[int] = ..., groupId: _Optional[int] = ...) -> None: ...

class ProtoManagerLightTraderListRes(_message.Message):
    __slots__ = ("payloadType", "trader", "hasMore")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    TRADER_FIELD_NUMBER: _ClassVar[int]
    HASMORE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    trader: _containers.RepeatedCompositeFieldContainer[_CSModelMessages_External_pb2.ProtoManagerLightTrader]
    hasMore: bool
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., trader: _Optional[_Iterable[_Union[_CSModelMessages_External_pb2.ProtoManagerLightTrader, _Mapping]]] = ..., hasMore: bool = ...) -> None: ...

class ProtoSubscribeSpotQuotesReq(_message.Message):
    __slots__ = ("payloadType", "symbolId", "subscribeToSpotTimestamp")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    SYMBOLID_FIELD_NUMBER: _ClassVar[int]
    SUBSCRIBETOSPOTTIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    symbolId: _containers.RepeatedScalarFieldContainer[int]
    subscribeToSpotTimestamp: bool
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., symbolId: _Optional[_Iterable[int]] = ..., subscribeToSpotTimestamp: bool = ...) -> None: ...

class ProtoSubscribeSpotQuotesRes(_message.Message):
    __slots__ = ("payloadType",)
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ...) -> None: ...

class ProtoUnsubscribeSpotQuotesReq(_message.Message):
    __slots__ = ("payloadType", "symbolId")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    SYMBOLID_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    symbolId: _containers.RepeatedScalarFieldContainer[int]
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., symbolId: _Optional[_Iterable[int]] = ...) -> None: ...

class ProtoUnsubscribeSpotQuotesRes(_message.Message):
    __slots__ = ("payloadType",)
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ...) -> None: ...

class ProtoSpotEvent(_message.Message):
    __slots__ = ("payloadType", "symbolId", "bid", "ask", "high", "low", "sessionClose", "timestamp")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    SYMBOLID_FIELD_NUMBER: _ClassVar[int]
    BID_FIELD_NUMBER: _ClassVar[int]
    ASK_FIELD_NUMBER: _ClassVar[int]
    HIGH_FIELD_NUMBER: _ClassVar[int]
    LOW_FIELD_NUMBER: _ClassVar[int]
    SESSIONCLOSE_FIELD_NUMBER: _ClassVar[int]
    TIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    symbolId: int
    bid: int
    ask: int
    high: int
    low: int
    sessionClose: int
    timestamp: int
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., symbolId: _Optional[int] = ..., bid: _Optional[int] = ..., ask: _Optional[int] = ..., high: _Optional[int] = ..., low: _Optional[int] = ..., sessionClose: _Optional[int] = ..., timestamp: _Optional[int] = ...) -> None: ...

class ProtoTrendbarListReq(_message.Message):
    __slots__ = ("payloadType", "symbolId", "period", "fromTimestamp", "toTimestamp", "count", "type")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    SYMBOLID_FIELD_NUMBER: _ClassVar[int]
    PERIOD_FIELD_NUMBER: _ClassVar[int]
    FROMTIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    TOTIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    COUNT_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    symbolId: int
    period: _CSModelMessages_External_pb2.ProtoTimeframe
    fromTimestamp: int
    toTimestamp: int
    count: int
    type: _CSModelMessages_External_pb2.ProtoTrendbarType
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., symbolId: _Optional[int] = ..., period: _Optional[_Union[_CSModelMessages_External_pb2.ProtoTimeframe, str]] = ..., fromTimestamp: _Optional[int] = ..., toTimestamp: _Optional[int] = ..., count: _Optional[int] = ..., type: _Optional[_Union[_CSModelMessages_External_pb2.ProtoTrendbarType, str]] = ...) -> None: ...

class ProtoTrendbarListRes(_message.Message):
    __slots__ = ("payloadType", "trendbar", "type", "hasMore")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    TRENDBAR_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    HASMORE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    trendbar: _containers.RepeatedCompositeFieldContainer[_CSModelMessages_External_pb2.ProtoTrendbar]
    type: _CSModelMessages_External_pb2.ProtoTrendbarType
    hasMore: bool
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., trendbar: _Optional[_Iterable[_Union[_CSModelMessages_External_pb2.ProtoTrendbar, _Mapping]]] = ..., type: _Optional[_Union[_CSModelMessages_External_pb2.ProtoTrendbarType, str]] = ..., hasMore: bool = ...) -> None: ...

class ProtoInsertTrendbarReq(_message.Message):
    __slots__ = ("payloadType", "symbolId", "timeframe", "trendbar")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    SYMBOLID_FIELD_NUMBER: _ClassVar[int]
    TIMEFRAME_FIELD_NUMBER: _ClassVar[int]
    TRENDBAR_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    symbolId: int
    timeframe: _CSModelMessages_External_pb2.ProtoTimeframe
    trendbar: _containers.RepeatedCompositeFieldContainer[_CSModelMessages_External_pb2.ProtoInsertTrendbar]
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., symbolId: _Optional[int] = ..., timeframe: _Optional[_Union[_CSModelMessages_External_pb2.ProtoTimeframe, str]] = ..., trendbar: _Optional[_Iterable[_Union[_CSModelMessages_External_pb2.ProtoInsertTrendbar, _Mapping]]] = ...) -> None: ...

class ProtoInsertTrendbarRes(_message.Message):
    __slots__ = ("payloadType", "error")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    ERROR_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    error: _containers.RepeatedCompositeFieldContainer[_CSModelMessages_External_pb2.ProtoInsertTrendbarError]
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., error: _Optional[_Iterable[_Union[_CSModelMessages_External_pb2.ProtoInsertTrendbarError, _Mapping]]] = ...) -> None: ...

class ProtoRebuildTrendbarsReq(_message.Message):
    __slots__ = ("payloadType", "symbolId", "recalculateFromPeriod", "fromTimestamp", "toTimestamp")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    SYMBOLID_FIELD_NUMBER: _ClassVar[int]
    RECALCULATEFROMPERIOD_FIELD_NUMBER: _ClassVar[int]
    FROMTIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    TOTIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    symbolId: int
    recalculateFromPeriod: _CSModelMessages_External_pb2.ProtoTrendbarPeriod
    fromTimestamp: int
    toTimestamp: int
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., symbolId: _Optional[int] = ..., recalculateFromPeriod: _Optional[_Union[_CSModelMessages_External_pb2.ProtoTrendbarPeriod, str]] = ..., fromTimestamp: _Optional[int] = ..., toTimestamp: _Optional[int] = ...) -> None: ...

class ProtoRebuildTrendbarsRes(_message.Message):
    __slots__ = ("payloadType",)
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ...) -> None: ...

class ProtoDeleteTrendbarReq(_message.Message):
    __slots__ = ("payloadType", "symbolId", "timeframe", "timestamp")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    SYMBOLID_FIELD_NUMBER: _ClassVar[int]
    TIMEFRAME_FIELD_NUMBER: _ClassVar[int]
    TIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    symbolId: int
    timeframe: _CSModelMessages_External_pb2.ProtoTimeframe
    timestamp: _containers.RepeatedScalarFieldContainer[int]
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., symbolId: _Optional[int] = ..., timeframe: _Optional[_Union[_CSModelMessages_External_pb2.ProtoTimeframe, str]] = ..., timestamp: _Optional[_Iterable[int]] = ...) -> None: ...

class ProtoDeleteTrendbarRes(_message.Message):
    __slots__ = ("payloadType",)
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ...) -> None: ...

class ProtoLiquidityFeedStatusReq(_message.Message):
    __slots__ = ("payloadType", "liquidityFeedId")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    LIQUIDITYFEEDID_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    liquidityFeedId: int
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., liquidityFeedId: _Optional[int] = ...) -> None: ...

class ProtoLiquidityFeedStatusRes(_message.Message):
    __slots__ = ("payloadType", "pricingLoggedOn", "pricingEnabled", "tradingLoggedOn", "tradingEnabled", "statusTimestamp")
    PAYLOADTYPE_FIELD_NUMBER: _ClassVar[int]
    PRICINGLOGGEDON_FIELD_NUMBER: _ClassVar[int]
    PRICINGENABLED_FIELD_NUMBER: _ClassVar[int]
    TRADINGLOGGEDON_FIELD_NUMBER: _ClassVar[int]
    TRADINGENABLED_FIELD_NUMBER: _ClassVar[int]
    STATUSTIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    payloadType: _CSModelMessages_External_pb2.ProtoCSPayloadType
    pricingLoggedOn: bool
    pricingEnabled: bool
    tradingLoggedOn: bool
    tradingEnabled: bool
    statusTimestamp: int
    def __init__(self, payloadType: _Optional[_Union[_CSModelMessages_External_pb2.ProtoCSPayloadType, str]] = ..., pricingLoggedOn: bool = ..., pricingEnabled: bool = ..., tradingLoggedOn: bool = ..., tradingEnabled: bool = ..., statusTimestamp: _Optional[int] = ...) -> None: ...
