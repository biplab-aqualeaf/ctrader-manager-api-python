import proto.CommonModelMessages_External_pb2 as _CommonModelMessages_External_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class ProtoCSPayloadType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    PROTO_SPOT_EVENT: _ClassVar[ProtoCSPayloadType]
    PROTO_TRENDBAR_LIST_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_TRENDBAR_LIST_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_ORDER_ERROR_EVENT: _ClassVar[ProtoCSPayloadType]
    PROTO_VERSION_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_VERSION_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_MANAGER_BY_ID_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_MANAGER_BY_ID_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_MANAGER_LIGHT_TRADER_LIST_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_MANAGER_LIGHT_TRADER_LIST_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_EXECUTION_EVENT: _ClassVar[ProtoCSPayloadType]
    PROTO_MANAGER_AUTH_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_MANAGER_AUTH_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_CHANGE_TRADER_PASSWORD_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_CHANGE_TRADER_PASSWORD_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_CHANGE_MANAGER_PASSWORD_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_CHANGE_MANAGER_PASSWORD_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_CHECK_TRADER_PASSWORD_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_CHECK_TRADER_PASSWORD_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_CHECK_MANAGER_PASSWORD_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_CHECK_MANAGER_PASSWORD_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_SERVER_TIME_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_SERVER_TIME_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_ORDER_DETAILS_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_ORDER_DETAILS_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_POSITION_MARGIN_CHANGED_EVENT: _ClassVar[ProtoCSPayloadType]
    PROTO_RECALCULATE_ACCOUNT_MARGIN_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_RECALCULATE_ACCOUNT_MARGIN_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_RECALCULATE_SYMBOL_MARGIN_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_RECALCULATE_SYMBOL_MARGIN_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_RECALCULATE_DYNAMIC_LEVERAGE_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_RECALCULATE_DYNAMIC_LEVERAGE_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_MANAGER_BALANCE_TRANSFER_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_MANAGER_BALANCE_TRANSFER_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_CRUD_SCHEDULE_PROFILE_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_CRUD_SCHEDULE_PROFILE_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_SCHEDULE_PROFILE_CHANGED_EVENT: _ClassVar[ProtoCSPayloadType]
    PROTO_SCHEDULE_PROFILE_LIST_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_SCHEDULE_PROFILE_LIST_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_CRUD_COMMISSION_PROFILE_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_CRUD_COMMISSION_PROFILE_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_COMMISSION_PROFILE_CHANGED_EVENT: _ClassVar[ProtoCSPayloadType]
    PROTO_COMMISSION_PROFILE_LIST_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_COMMISSION_PROFILE_LIST_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_CRUD_VOLUME_PROFILE_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_CRUD_VOLUME_PROFILE_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_VOLUME_PROFILE_CHANGED_EVENT: _ClassVar[ProtoCSPayloadType]
    PROTO_VOLUME_PROFILE_LIST_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_VOLUME_PROFILE_LIST_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_CRUD_EXECUTION_PROFILE_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_CRUD_EXECUTION_PROFILE_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_EXECUTION_PROFILE_CHANGED_EVENT: _ClassVar[ProtoCSPayloadType]
    PROTO_EXECUTION_PROFILE_LIST_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_EXECUTION_PROFILE_LIST_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_CRUD_PROTECTION_PROFILE_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_CRUD_PROTECTION_PROFILE_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_PROTECTION_PROFILE_CHANGED_EVENT: _ClassVar[ProtoCSPayloadType]
    PROTO_PROTECTION_PROFILE_LIST_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_PROTECTION_PROFILE_LIST_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_CRUD_SWAP_FREE_PROFILE_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_CRUD_SWAP_FREE_PROFILE_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_SWAP_FREE_PROFILE_CHANGED_EVENT: _ClassVar[ProtoCSPayloadType]
    PROTO_SWAP_FREE_PROFILE_LIST_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_SWAP_FREE_PROFILE_LIST_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_CRUD_HOLIDAY_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_CRUD_HOLIDAY_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_HOLIDAY_CHANGED_EVENT: _ClassVar[ProtoCSPayloadType]
    PROTO_HOLIDAY_LIST_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_HOLIDAY_LIST_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_CRUD_HOLIDAY_PROFILE_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_CRUD_HOLIDAY_PROFILE_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_HOLIDAY_PROFILE_CHANGED_EVENT: _ClassVar[ProtoCSPayloadType]
    PROTO_TRADER_LIST_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_TRADER_LIST_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_POSITION_LIST_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_POSITION_LIST_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_PENDING_ORDER_LIST_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_PENDING_ORDER_LIST_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_MANAGER_LIST_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_MANAGER_LIST_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_BALANCE_HISTORY_LIST_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_BALANCE_HISTORY_LIST_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_EXPOSURE_SYMBOL_LIST_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_EXPOSURE_SYMBOL_LIST_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_SERVER_SETTINGS_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_SERVER_SETTINGS_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_PRICE_STREAM_LIST_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_PRICE_STREAM_LIST_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_LIQUIDITY_FEED_LIST_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_LIQUIDITY_FEED_LIST_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_MANAGER_DEAL_LIST_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_MANAGER_DEAL_LIST_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_COUNTRY_LIST_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_COUNTRY_LIST_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_ASSET_CLASS_LIST_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_ASSET_CLASS_LIST_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_ORDER_MANAGER_LIST_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_ORDER_MANAGER_LIST_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_HOLIDAY_PROFILE_LIST_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_HOLIDAY_PROFILE_LIST_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_MANAGER_DEAL_LIST_BY_POSITION_ID_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_MANAGER_DEAL_LIST_BY_POSITION_ID_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_MANAGER__ORDER_LIST_BY_POSITION_ID_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_MANAGER__ORDER_LIST_BY_POSITION_ID_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_SYMBOL_CATEGORY_LIST_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_SYMBOL_CATEGORY_LIST_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_ASSET_LIST_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_ASSET_LIST_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_MANAGER_SYMBOL_LIST_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_MANAGER_SYMBOL_LIST_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_DYNAMIC_LEVERAGE_LIST_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_DYNAMIC_LEVERAGE_LIST_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_GSL_SCHEDULE_LIST_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_GSL_SCHEDULE_LIST_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_LIGHT_GROUP_LIST_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_LIGHT_GROUP_LIST_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_GROUP_BY_ID_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_GROUP_BY_ID_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_LIQUIDITY_FEED_SYMBOL_LIST_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_LIQUIDITY_FEED_SYMBOL_LIST_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_LIGHT_SWAP_AND_DIVIDEND_PROFILE_LIST_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_LIGHT_SWAP_AND_DIVIDEND_PROFILE_LIST_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_SWAP_AND_DIVIDEND_PROFILE_BY_ID_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_SWAP_AND_DIVIDEND_PROFILE_BY_ID_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_CRUD_TRADER_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_CRUD_TRADER_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_TRADER_CHANGED_EVENT: _ClassVar[ProtoCSPayloadType]
    PROTO_CRUD_GROUP_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_CRUD_GROUP_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_GROUP_CHANGED_EVENT: _ClassVar[ProtoCSPayloadType]
    PROTO_CRUD_SYMBOL_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_CRUD_SYMBOL_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_CRUD_MANAGER_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_CRUD_MANAGER_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_MANAGER_CHANGED_EVENT: _ClassVar[ProtoCSPayloadType]
    PROTO_CRUD_SWAP_AND_DIVIDEND_PROFILE_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_CRUD_SWAP_AND_DIVIDEND_PROFILE_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_SWAP_AND_DIVIDEND_PROFILE_CHANGED_EVENT: _ClassVar[ProtoCSPayloadType]
    PROTO_UPDATE_SERVER_SETTINGS_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_UPDATE_SERVER_SETTINGS_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_SERVER_SETTINGS_CHANGED_EVENT: _ClassVar[ProtoCSPayloadType]
    PROTO_CHANGE_BALANCE_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_CHANGE_BALANCE_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_PRICE_STREAM_CREATE_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_PRICE_STREAM_CREATE_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_PRICE_STREAM_DELETE_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_PRICE_STREAM_DELETE_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_PRICE_STREAM_UPDATE_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_PRICE_STREAM_UPDATE_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_PRICE_STREAM_CHANGED_EVENT: _ClassVar[ProtoCSPayloadType]
    PROTO_CRUD_ASSET_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_CRUD_ASSET_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_ASSET_CHANGED_EVENT: _ClassVar[ProtoCSPayloadType]
    PROTO_CRUD_LIQUIDITY_FEED_SYMBOL_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_CRUD_LIQUIDITY_FEED_SYMBOL_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_LIQUIDITY_FEED_SYMBOL_CHANGED_EVENT: _ClassVar[ProtoCSPayloadType]
    PROTO_INSERT_TRENDBAR_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_INSERT_TRENDBAR_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_MANAGER_SYMBOL_CHANGED_EVENT: _ClassVar[ProtoCSPayloadType]
    PROTO_CRUD_DYNAMIC_LEVERAGE_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_CRUD_DYNAMIC_LEVERAGE_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_DYNAMIC_LEVERAGE_CHANGED_EVENT: _ClassVar[ProtoCSPayloadType]
    PROTO_TRADER_PERMISSION_LOSE_EVENT: _ClassVar[ProtoCSPayloadType]
    PROTO_CRUD_GSL_SCHEDULE_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_CRUD_GSL_SCHEDULE_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_GSL_SCHEDULE_CHANGED_EVENT: _ClassVar[ProtoCSPayloadType]
    PROTO_CREATE_SYMBOL_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_CREATE_SYMBOL_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_SYMBOL_ARCHIVED_EVENT: _ClassVar[ProtoCSPayloadType]
    PROTO_SYMBOL_RESTORED_EVENT: _ClassVar[ProtoCSPayloadType]
    PROTO_CRUD_TRADE_NOTIFICATION_PROFILE_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_CRUD_TRADE_NOTIFICATION_PROFILE_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_CRUD_TRADE_NOTIFICATION_PROFILE_CHANGED_EVENT: _ClassVar[ProtoCSPayloadType]
    PROTO_CRUD_TRADE_NOTIFICATION_PROFILE_LIST_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_CRUD_TRADE_NOTIFICATION_PROFILE_LIST_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_DELETE_TRENDBAR_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_DELETE_TRENDBAR_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_SUBSCRIBE_SPOT_QUOTES_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_SUBSCRIBE_SPOT_QUOTES_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_UNSUBSCRIBE_SPOT_QUOTES_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_UNSUBSCRIBE_SPOT_QUOTES_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_TRADER_BY_ID_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_TRADER_BY_ID_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_MANAGER_GET_DEAL_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_MANAGER_GET_DEAL_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_MANAGER_CLOSED_POSITION_LIST_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_MANAGER_CLOSED_POSITION_LIST_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_TRADER_LOGON_EVENT: _ClassVar[ProtoCSPayloadType]
    PROTO_TRADER_LOGOUT_EVENT: _ClassVar[ProtoCSPayloadType]
    PROTO_MANAGER_NEW_ORDER_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_MANAGER_AMEND_ORDER_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_MANAGER_CANCEL_ORDER_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_MANAGER_AMEND_POSITION_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_MANAGER_CLOSE_POSITION_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_REBUILD_TRENDBARS_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_REBUILD_TRENDBARS_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_POSITION_DETAILS_LITE_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_POSITION_DETAILS_LITE_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_MANAGER_CHANGE_BONUS_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_MANAGER_CHANGE_BONUS_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_BONUS_HISTORY_LIST_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_BONUS_HISTORY_LIST_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_LIQUIDITY_FEED_STATUS_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_LIQUIDITY_FEED_STATUS_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_DEALING_SETTINGS_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_DEALING_SETTINGS_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_UPDATE_DEALING_SETTINGS_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_UPDATE_DEALING_SETTINGS_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_NEW_MANUAL_DEAL_EVENT: _ClassVar[ProtoCSPayloadType]
    PROTO_MANUAL_DEAL_LIST_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_MANUAL_DEAL_LIST_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_MANUAL_DEAL_CLAIM_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_MANUAL_DEAL_CLAIM_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_MANUAL_DEAL_CLAIMED_EVENT: _ClassVar[ProtoCSPayloadType]
    PROTO_MANUAL_DEAL_UNCLAIM_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_MANUAL_DEAL_UNCLAIM_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_MANUAL_DEAL_UNCLAIMED_EVENT: _ClassVar[ProtoCSPayloadType]
    PROTO_MANUAL_DEAL_RESET_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_MANUAL_DEAL_RESET_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_MANUAL_DEAL_REJECT_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_MANUAL_DEAL_REJECT_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_MANUAL_DEAL_EXECUTE_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_MANUAL_DEAL_EXECUTE_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_MANUAL_DEAL_PROCESSED_EVENT: _ClassVar[ProtoCSPayloadType]
    PROTO_DEALER_NEW_ORDER_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_DEALER_AMEND_ORDER_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_DEALER_CANCEL_ORDER_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_DEALER_AMEND_POSITION_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_DEALER_CLOSE_POSITION_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_DEALING_SETTINGS_UPDATED_EVENT: _ClassVar[ProtoCSPayloadType]
    PROTO_ASSET_CLASS_CHANGED_EVENT: _ClassVar[ProtoCSPayloadType]
    PROTO_ASSET_CLASS_DELETED_EVENT: _ClassVar[ProtoCSPayloadType]
    PROTO_SYMBOL_CATEGORY_CHANGED_EVENT: _ClassVar[ProtoCSPayloadType]
    PROTO_SYMBOL_CATEGORY_DELETED_EVENT: _ClassVar[ProtoCSPayloadType]
    PROTO_MANAGER_GET_AUTH_TOKEN_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_MANAGER_GET_AUTH_TOKEN_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_GET_ORDER_ACTION_IP_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_GET_ORDER_ACTION_IP_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_SYMBOLS_FOR_CONVERSION_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_SYMBOLS_FOR_CONVERSION_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_FORCE_CLOSE_POSITION_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_FORCE_OPEN_POSITION_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_CRUD_MAX_AUTO_EXECUTION_SIZE_PROFILE_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_CRUD_MAX_AUTO_EXECUTION_SIZE_PROFILE_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_CRUD_MAX_AUTO_EXECUTION_SIZE_PROFILE_CHANGED_EVENT: _ClassVar[ProtoCSPayloadType]
    PROTO_CRUD_MAX_AUTO_EXECUTION_SIZE_PROFILE_LIST_REQ: _ClassVar[ProtoCSPayloadType]
    PROTO_CRUD_MAX_AUTO_EXECUTION_SIZE_PROFILE_LIST_RES: _ClassVar[ProtoCSPayloadType]
    PROTO_HELLO_EVENT: _ClassVar[ProtoCSPayloadType]

class ProtoCSErrorCode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    NOT_ENOUGH_MONEY: _ClassVar[ProtoCSErrorCode]
    NOT_ENOUGH_RIGHTS: _ClassVar[ProtoCSErrorCode]
    AUTHENTICATION_FAILED: _ClassVar[ProtoCSErrorCode]
    POSITION_NOT_FOUND: _ClassVar[ProtoCSErrorCode]
    POSITION_LOCKED: _ClassVar[ProtoCSErrorCode]
    CHANGE_BALANCE_BAD_AMOUNT: _ClassVar[ProtoCSErrorCode]
    NO_QUOTES: _ClassVar[ProtoCSErrorCode]
    TRADING_DISABLED: _ClassVar[ProtoCSErrorCode]
    TRADING_NOT_ALLOWED: _ClassVar[ProtoCSErrorCode]
    TRADING_BAD_VOLUME: _ClassVar[ProtoCSErrorCode]
    TRADER_NOT_FOUND: _ClassVar[ProtoCSErrorCode]
    TRADER_GROUP_NOT_FOUND: _ClassVar[ProtoCSErrorCode]
    RECONCILIATION_IN_PROGRESS: _ClassVar[ProtoCSErrorCode]
    ALREADY_LOGGED_IN: _ClassVar[ProtoCSErrorCode]
    TOO_MANY_POSITIONS: _ClassVar[ProtoCSErrorCode]
    ORDER_NOT_FOUND: _ClassVar[ProtoCSErrorCode]
    TRADING_BAD_STOPS: _ClassVar[ProtoCSErrorCode]
    ALREADY_DELETED: _ClassVar[ProtoCSErrorCode]
    WRONG_LEVERAGE: _ClassVar[ProtoCSErrorCode]
    TRADING_BAD_EXPIRATION_DATE: _ClassVar[ProtoCSErrorCode]
    ALREADY_SUBSCRIBED: _ClassVar[ProtoCSErrorCode]
    REQUEST_FREQUENCY_EXCEEDED: _ClassVar[ProtoCSErrorCode]
    POSITION_NOT_OPEN: _ClassVar[ProtoCSErrorCode]
    WRONG_TIME_SEQUENCE: _ClassVar[ProtoCSErrorCode]
    FORBID_WITH_TRADING_ENABLED: _ClassVar[ProtoCSErrorCode]
    INCORRECT_POSITION_ID: _ClassVar[ProtoCSErrorCode]
    TRADER_HAS_POSITIONS: _ClassVar[ProtoCSErrorCode]
    UNKNOWN_LIQIDITY_FEED: _ClassVar[ProtoCSErrorCode]
    ASSET_CLASS_ALREADY_EXIST: _ClassVar[ProtoCSErrorCode]
    ASSET_CLASS_IS_NOT_EMPTY: _ClassVar[ProtoCSErrorCode]
    TRADING_BAD_PRICES: _ClassVar[ProtoCSErrorCode]
    UNABLE_TO_FORWARD_COMMAND: _ClassVar[ProtoCSErrorCode]
    UNKNOWN_SYMBOL: _ClassVar[ProtoCSErrorCode]
    INCORRECT_BOUNDARIES: _ClassVar[ProtoCSErrorCode]
    SYMBOL_NOT_FOUND: _ClassVar[ProtoCSErrorCode]
    DEAL_NOT_FOUND: _ClassVar[ProtoCSErrorCode]
    POSITION_CONCURRENT_CHANGE: _ClassVar[ProtoCSErrorCode]
    NOT_INTRODUCING_BROKER: _ClassVar[ProtoCSErrorCode]
    INTRODUCING_BROKER_CYCLE: _ClassVar[ProtoCSErrorCode]
    UNABLE_TO_CANCEL_ORDER: _ClassVar[ProtoCSErrorCode]
    UNABLE_TO_AMEND_ORDER: _ClassVar[ProtoCSErrorCode]
    UNKNOWN_DEPOSIT_CURRENCY: _ClassVar[ProtoCSErrorCode]
    DEPOSIT_CURRENCY_NOT_ALLOWED: _ClassVar[ProtoCSErrorCode]
    SHORT_SELLING_NOT_ALLOWED: _ClassVar[ProtoCSErrorCode]
    CHANGE_BONUS_BAD_AMOUNT: _ClassVar[ProtoCSErrorCode]
    SERVER_IS_UNDER_MAINTENANCE: _ClassVar[ProtoCSErrorCode]
    TRADING_BAD_STAKE: _ClassVar[ProtoCSErrorCode]
    GUI_SETTINGS_NOT_FOUND: _ClassVar[ProtoCSErrorCode]
    PROTECTION_IS_TOO_CLOSE_TO_MARKET: _ClassVar[ProtoCSErrorCode]
    ORDER_TYPE_NOT_ALLOWED: _ClassVar[ProtoCSErrorCode]
    INVALID_DATA: _ClassVar[ProtoCSErrorCode]
    NO_SUCH_LOGIN: _ClassVar[ProtoCSErrorCode]
    MAX_EXPOSURE_REACHED: _ClassVar[ProtoCSErrorCode]
    PENDING_EXECUTION: _ClassVar[ProtoCSErrorCode]
    FORBID_WITH_SUBSCRIPTION_ENABLED: _ClassVar[ProtoCSErrorCode]
    NOT_SUBSCRIBED_TO_SPOTS: _ClassVar[ProtoCSErrorCode]
    DAILY_EQUITY_NOT_FOUND: _ClassVar[ProtoCSErrorCode]
    STRATEGY_NOT_FOUND: _ClassVar[ProtoCSErrorCode]
    SYMBOL_NAME_ALREADY_EXIST: _ClassVar[ProtoCSErrorCode]
    HIDDEN_HISTORY: _ClassVar[ProtoCSErrorCode]
    OPERATION_NOT_ALLOWED: _ClassVar[ProtoCSErrorCode]
    CHANNEL_IS_BLOCKED: _ClassVar[ProtoCSErrorCode]
    NOT_SUBSCRIBED_TO_DEPTHS: _ClassVar[ProtoCSErrorCode]
    SQA_NOT_ACTIVATED: _ClassVar[ProtoCSErrorCode]
    SQA_ALREADY_ACTIVATED: _ClassVar[ProtoCSErrorCode]
    CONNECTIONS_LIMIT_EXCEEDED: _ClassVar[ProtoCSErrorCode]
    WORSE_GSL_NOT_ALLOWED: _ClassVar[ProtoCSErrorCode]
    SYMBOL_HAS_HOLIDAY: _ClassVar[ProtoCSErrorCode]
    RESERVED_3: _ClassVar[ProtoCSErrorCode]
    RESERVED_4: _ClassVar[ProtoCSErrorCode]
    RESERVED_5: _ClassVar[ProtoCSErrorCode]

class ProtoResultCode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    RET_OK: _ClassVar[ProtoResultCode]
    RET_OK_NONE: _ClassVar[ProtoResultCode]
    RET_ERROR: _ClassVar[ProtoResultCode]
    RET_INVALID_DATA: _ClassVar[ProtoResultCode]
    RET_TECH_PROBLEM: _ClassVar[ProtoResultCode]
    RET_OLD_VERSION: _ClassVar[ProtoResultCode]
    RET_NO_CONNECT: _ClassVar[ProtoResultCode]
    RET_NOT_ENOUGH_RIGHTS: _ClassVar[ProtoResultCode]
    RET_TOO_FREQUENT: _ClassVar[ProtoResultCode]
    RET_MALFUNCTION: _ClassVar[ProtoResultCode]
    RET_GENERATE_KEY: _ClassVar[ProtoResultCode]
    RET_SECURITY_SESSION: _ClassVar[ProtoResultCode]
    RET_NO_SUCH_LOGIN: _ClassVar[ProtoResultCode]
    RET_ACCOUNT_DISABLED: _ClassVar[ProtoResultCode]
    RET_BAD_ACCOUNT_INFO: _ClassVar[ProtoResultCode]
    RET_PUBLIC_KEY_MISSING: _ClassVar[ProtoResultCode]
    RET_TRADE_TIMEOUT: _ClassVar[ProtoResultCode]
    RET_TRADE_BAD_PRICES: _ClassVar[ProtoResultCode]
    RET_TRADE_BAD_STOPS: _ClassVar[ProtoResultCode]
    RET_TRADE_BAD_VOLUME: _ClassVar[ProtoResultCode]
    RET_TRADE_MARKET_CLOSED: _ClassVar[ProtoResultCode]
    RET_TRADE_DISABLE: _ClassVar[ProtoResultCode]
    RET_TRADE_NO_MONEY: _ClassVar[ProtoResultCode]
    RET_TRADE_PRICE_CHANGED: _ClassVar[ProtoResultCode]
    RET_TRADE_BROKER_BUSY: _ClassVar[ProtoResultCode]
    RET_TRADE_REQUOTE: _ClassVar[ProtoResultCode]
    RET_TRADE_ORDER_LOCKED: _ClassVar[ProtoResultCode]
    RET_TRADE_LONG_ONLY: _ClassVar[ProtoResultCode]
    RET_TRADE_TOO_MANY_REQ: _ClassVar[ProtoResultCode]
    RET_TRADE_ACCEPTED: _ClassVar[ProtoResultCode]
    RET_TRADE_PROCESS: _ClassVar[ProtoResultCode]
    RET_TRADE_USER_CANCEL: _ClassVar[ProtoResultCode]
    RET_TRADE_MODIFY_DENIED: _ClassVar[ProtoResultCode]
    RET_TRADE_CONTEXT_BUSY: _ClassVar[ProtoResultCode]
    RET_TRADE_EXPIRATION_DENIED: _ClassVar[ProtoResultCode]
    RET_TRADE_TOO_MANY_ORDERS: _ClassVar[ProtoResultCode]
    RET_TRADE_HEDGE_PROHIBITED: _ClassVar[ProtoResultCode]
    RET_TRADE_MAX_EXPOSURE_REACHED: _ClassVar[ProtoResultCode]
    RET_PENDING_EXECUTION: _ClassVar[ProtoResultCode]
    RET_FORBID_WITH_SUBSCRIPTION_ENABLED: _ClassVar[ProtoResultCode]
    RET_NOT_SUBSCRIBED_TO_SPOTS: _ClassVar[ProtoResultCode]
    RET_DAILY_EQUITY_NOT_FOUND: _ClassVar[ProtoResultCode]
    RET_STRATEGY_NOT_FOUND: _ClassVar[ProtoResultCode]
    RET_NOT_SUBSCRIBED_TO_DEPTHS: _ClassVar[ProtoResultCode]
    RET_RESERVED_1: _ClassVar[ProtoResultCode]
    RET_RESERVED_2: _ClassVar[ProtoResultCode]
    RET_RESERVED_3: _ClassVar[ProtoResultCode]

class ProtoActionType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    ACTION_CREATE_STOP_LOSS_TAKE_PROFIT: _ClassVar[ProtoActionType]
    ACTION_AMEND_STOP_LOSS_TAKE_PROFIT: _ClassVar[ProtoActionType]
    ACTION_CANCEL_STOP_LOSS_TAKE_PROFIT: _ClassVar[ProtoActionType]
    ACTION_CREATE_CLOSING_ORDER: _ClassVar[ProtoActionType]
    ACTION_CREATE_ORDER: _ClassVar[ProtoActionType]
    ACTION_CANCEL_PENDING_ORDER: _ClassVar[ProtoActionType]
    ACTION_AMEND_OPEN_PENDING_ORDER: _ClassVar[ProtoActionType]
    ACTION_CREATE_OCO_LINK: _ClassVar[ProtoActionType]
    ACTION_CANCEL_OCO_LINK: _ClassVar[ProtoActionType]

class ProtoActionStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    ACTION_PENDING: _ClassVar[ProtoActionStatus]
    ACTION_STARTED: _ClassVar[ProtoActionStatus]
    ACTION_PASSED: _ClassVar[ProtoActionStatus]
    ACTION_FAILED: _ClassVar[ProtoActionStatus]
    ACTION_ERROR: _ClassVar[ProtoActionStatus]

class ProtoChangeBalanceType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    BALANCE_DEPOSIT: _ClassVar[ProtoChangeBalanceType]
    BALANCE_WITHDRAW: _ClassVar[ProtoChangeBalanceType]
    BALANCE_CLOSE_POSITION: _ClassVar[ProtoChangeBalanceType]
    BALANCE_DEPOSIT_STRATEGY_COMMISSION_INNER: _ClassVar[ProtoChangeBalanceType]
    BALANCE_WITHDRAW_STRATEGY_COMMISSION_INNER: _ClassVar[ProtoChangeBalanceType]
    BALANCE_DEPOSIT_IB_COMMISSIONS: _ClassVar[ProtoChangeBalanceType]
    BALANCE_WITHDRAW_IB_SHARED_PERCENTAGE: _ClassVar[ProtoChangeBalanceType]
    BALANCE_DEPOSIT_IB_SHARED_PERCENTAGE_FROM_SUB_IB: _ClassVar[ProtoChangeBalanceType]
    BALANCE_DEPOSIT_IB_SHARED_PERCENTAGE_FROM_BROKER: _ClassVar[ProtoChangeBalanceType]
    BALANCE_DEPOSIT_REBATE: _ClassVar[ProtoChangeBalanceType]
    BALANCE_WITHDRAW_REBATE: _ClassVar[ProtoChangeBalanceType]
    BALANCE_DEPOSIT_STRATEGY_COMMISSION_OUTER: _ClassVar[ProtoChangeBalanceType]
    BALANCE_WITHDRAW_STRATEGY_COMMISSION_OUTER: _ClassVar[ProtoChangeBalanceType]
    BALANCE_WITHDRAW_BONUS_COMPENSATION: _ClassVar[ProtoChangeBalanceType]
    BALANCE_WITHDRAW_IB_SHARED_PERCENTAGE_TO_BROKER: _ClassVar[ProtoChangeBalanceType]
    BALANCE_DEPOSIT_DIVIDENDS: _ClassVar[ProtoChangeBalanceType]
    BALANCE_WITHDRAW_DIVIDENDS: _ClassVar[ProtoChangeBalanceType]
    BALANCE_WITHDRAW_GSL_CHARGE: _ClassVar[ProtoChangeBalanceType]
    BALANCE_WITHDRAW_ROLLOVER: _ClassVar[ProtoChangeBalanceType]
    BALANCE_DEPOSIT_NONWITHDRAWABLE_BONUS: _ClassVar[ProtoChangeBalanceType]
    BALANCE_WITHDRAW_NONWITHDRAWABLE_BONUS: _ClassVar[ProtoChangeBalanceType]
    BALANCE_DEPOSIT_SWAP: _ClassVar[ProtoChangeBalanceType]
    BALANCE_WITHDRAW_SWAP: _ClassVar[ProtoChangeBalanceType]
    BALANCE_WITHDRAW_INVESTMENT_TO_STRATEGY: _ClassVar[ProtoChangeBalanceType]
    BALANCE_DEPOSIT_FROM_INVESTOR: _ClassVar[ProtoChangeBalanceType]
    BALANCE_DEPOSIT_RETURNED_INVESTMENT: _ClassVar[ProtoChangeBalanceType]
    BALANCE_WITHDRAW_BY_INVESTOR: _ClassVar[ProtoChangeBalanceType]
    BALANCE_DEPOSIT_MANAGEMENT_FEE: _ClassVar[ProtoChangeBalanceType]
    BALANCE_WITHDRAW_MANAGEMENT_FEE: _ClassVar[ProtoChangeBalanceType]
    BALANCE_DEPOSIT_PERFORMANCE_FEE: _ClassVar[ProtoChangeBalanceType]
    BALANCE_WITHDRAW_FOR_SUBACCOUNT: _ClassVar[ProtoChangeBalanceType]
    BALANCE_DEPOSIT_TO_SUBACCOUNT: _ClassVar[ProtoChangeBalanceType]
    BALANCE_WITHDRAW_FROM_SUBACCOUNT: _ClassVar[ProtoChangeBalanceType]
    BALANCE_DEPOSIT_FROM_SUBACCOUNT: _ClassVar[ProtoChangeBalanceType]
    BALANCE_WITHDRAW_COPY_FEE: _ClassVar[ProtoChangeBalanceType]
    BALANCE_WITHDRAW_INACTIVITY_FEE: _ClassVar[ProtoChangeBalanceType]
    BALANCE_DEPOSIT_TRANSFER: _ClassVar[ProtoChangeBalanceType]
    BALANCE_WITHDRAW_TRANSFER: _ClassVar[ProtoChangeBalanceType]
    BALANCE_DEPOSIT_CONVERTED_BONUS: _ClassVar[ProtoChangeBalanceType]
    BALANCE_DEPOSIT_NEGATIVE_BALANCE_PROTECTION: _ClassVar[ProtoChangeBalanceType]
    BALANCE_RESERVED_1: _ClassVar[ProtoChangeBalanceType]
    BALANCE_RESERVED_2: _ClassVar[ProtoChangeBalanceType]
    BALANCE_RESERVED_3: _ClassVar[ProtoChangeBalanceType]

class ProtoChangeBonusType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    BONUS_DEPOSIT: _ClassVar[ProtoChangeBonusType]
    BONUS_WITHDRAW: _ClassVar[ProtoChangeBonusType]

class ProtoPositionStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    POSITION_STATUS_OPEN: _ClassVar[ProtoPositionStatus]
    POSITION_STATUS_CLOSED: _ClassVar[ProtoPositionStatus]
    POSITION_STATUS_CREATED: _ClassVar[ProtoPositionStatus]
    POSITION_STATUS_ERROR: _ClassVar[ProtoPositionStatus]

class ProtoTradeSide(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    BUY: _ClassVar[ProtoTradeSide]
    SELL: _ClassVar[ProtoTradeSide]

class ProtoOrderType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    MARKET: _ClassVar[ProtoOrderType]
    LIMIT: _ClassVar[ProtoOrderType]
    STOP: _ClassVar[ProtoOrderType]
    STOP_LOSS_TAKE_PROFIT: _ClassVar[ProtoOrderType]
    MARKET_RANGE: _ClassVar[ProtoOrderType]
    STOP_LIMIT: _ClassVar[ProtoOrderType]

class ProtoTimeInForce(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    GOOD_TILL_DATE: _ClassVar[ProtoTimeInForce]
    GOOD_TILL_CANCEL: _ClassVar[ProtoTimeInForce]
    IMMEDIATE_OR_CANCEL: _ClassVar[ProtoTimeInForce]
    FILL_OR_KILL: _ClassVar[ProtoTimeInForce]
    MARKET_ON_OPEN: _ClassVar[ProtoTimeInForce]

class ProtoOrderStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    ORDER_STATUS_ACCEPTED: _ClassVar[ProtoOrderStatus]
    ORDER_STATUS_FILLED: _ClassVar[ProtoOrderStatus]
    ORDER_STATUS_REJECTED: _ClassVar[ProtoOrderStatus]
    ORDER_STATUS_EXPIRED: _ClassVar[ProtoOrderStatus]
    ORDER_STATUS_CANCELLED: _ClassVar[ProtoOrderStatus]
    ORDER_STATUS_RESERVED: _ClassVar[ProtoOrderStatus]

class ProtoOrderTriggerMethod(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    TRADE: _ClassVar[ProtoOrderTriggerMethod]
    OPPOSITE: _ClassVar[ProtoOrderTriggerMethod]
    DOUBLE_TRADE: _ClassVar[ProtoOrderTriggerMethod]
    DOUBLE_OPPOSITE: _ClassVar[ProtoOrderTriggerMethod]

class ProtoAccountType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    HEDGED: _ClassVar[ProtoAccountType]
    NETTED: _ClassVar[ProtoAccountType]
    SPREAD_BETTING: _ClassVar[ProtoAccountType]

class ProtoTotalMarginCalculationType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    MAX: _ClassVar[ProtoTotalMarginCalculationType]
    SUM: _ClassVar[ProtoTotalMarginCalculationType]
    NET: _ClassVar[ProtoTotalMarginCalculationType]

class ProtoAccessRights(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    FULL_ACCESS: _ClassVar[ProtoAccessRights]
    CLOSE_ONLY: _ClassVar[ProtoAccessRights]
    NO_TRADING: _ClassVar[ProtoAccessRights]
    NO_LOGIN: _ClassVar[ProtoAccessRights]

class ProtoGSLExecutionPolicy(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    DISABLED: _ClassVar[ProtoGSLExecutionPolicy]
    ENABLED_DECLINE_IF_A_BOOK: _ClassVar[ProtoGSLExecutionPolicy]
    ENABLED_FORCE_B_BOOK: _ClassVar[ProtoGSLExecutionPolicy]
    ENABLED_EXECUTE_INTO_SYMBOL_BOOK: _ClassVar[ProtoGSLExecutionPolicy]

class ProtoSymbolBookType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SYMBOL_BOOK_TYPE_BOOK_A: _ClassVar[ProtoSymbolBookType]
    SYMBOL_BOOK_TYPE_BOOK_B: _ClassVar[ProtoSymbolBookType]

class ProtoCommissionType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    USD_PER_MILLION_USD: _ClassVar[ProtoCommissionType]
    USD_PER_LOT: _ClassVar[ProtoCommissionType]
    PERCENTAGE_OF_VALUE: _ClassVar[ProtoCommissionType]
    QUOTE_CCY_PER_LOT: _ClassVar[ProtoCommissionType]

class ProtoTradingMode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    ENABLED: _ClassVar[ProtoTradingMode]
    DISABLED_WITHOUT_PENDINGS_EXECUTION: _ClassVar[ProtoTradingMode]
    DISABLED_WITH_PENDINGS_EXECUTION: _ClassVar[ProtoTradingMode]
    CLOSE_ONLY_MODE: _ClassVar[ProtoTradingMode]

class ProtoSwapCalculationType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    PIPS: _ClassVar[ProtoSwapCalculationType]
    PERCENTAGE: _ClassVar[ProtoSwapCalculationType]

class ProtoDayOfWeek(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    NONE: _ClassVar[ProtoDayOfWeek]
    MONDAY: _ClassVar[ProtoDayOfWeek]
    TUESDAY: _ClassVar[ProtoDayOfWeek]
    WEDNESDAY: _ClassVar[ProtoDayOfWeek]
    THURSDAY: _ClassVar[ProtoDayOfWeek]
    FRIDAY: _ClassVar[ProtoDayOfWeek]
    SATURDAY: _ClassVar[ProtoDayOfWeek]
    SUNDAY: _ClassVar[ProtoDayOfWeek]

class ProtoMinCommissionType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CURRENCY: _ClassVar[ProtoMinCommissionType]
    QUOTE_CURRENCY: _ClassVar[ProtoMinCommissionType]

class ProtoBookType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    BOOK_A: _ClassVar[ProtoBookType]
    BOOK_B: _ClassVar[ProtoBookType]

class ProtoBookRequestType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    ALL_BOOKS_REQUEST: _ClassVar[ProtoBookRequestType]
    BOOK_A_REQUEST: _ClassVar[ProtoBookRequestType]
    BOOK_B_REQUEST: _ClassVar[ProtoBookRequestType]

class ProtoSymbolDistanceType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SYMBOL_DISTANCE_IN_POINTS: _ClassVar[ProtoSymbolDistanceType]
    SYMBOL_DISTANCE_IN_PERCENTAGE: _ClassVar[ProtoSymbolDistanceType]

class ProtoCrudOperation(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    PROTO_CREATE: _ClassVar[ProtoCrudOperation]
    PROTO_UPDATE: _ClassVar[ProtoCrudOperation]
    PROTO_DELETE: _ClassVar[ProtoCrudOperation]
    PROTO_UPDATE_DIFF: _ClassVar[ProtoCrudOperation]

class ProtoServerSettingType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    END_OF_DAY_TIME: _ClassVar[ProtoServerSettingType]
    BOOK_B_ORDER_FILLING_STRATEGY: _ClassVar[ProtoServerSettingType]
    PRICE_FILTERING_ENABLED: _ClassVar[ProtoServerSettingType]
    DEPTH_THROTTLING_INTERVAL: _ClassVar[ProtoServerSettingType]
    DEPTH_THROTTLING_ENABLED: _ClassVar[ProtoServerSettingType]
    LIFETIME: _ClassVar[ProtoServerSettingType]
    METHOD_OF_LIFETIME_CALCULATION: _ClassVar[ProtoServerSettingType]
    EVERYONE_IS_IB: _ClassVar[ProtoServerSettingType]
    ALWAYS_MANUAL_ENABLED: _ClassVar[ProtoServerSettingType]
    MIN_GAP_TOLERANCE: _ClassVar[ProtoServerSettingType]
    MAX_GAP_TOLERANCE: _ClassVar[ProtoServerSettingType]
    MANUAL_DEAL_TIMEOUT: _ClassVar[ProtoServerSettingType]
    EOD_REPORT_TIME: _ClassVar[ProtoServerSettingType]
    MARGIN_RECALCULATION_TYPE: _ClassVar[ProtoServerSettingType]
    ADDITIONAL_B_BOOK_DELAY_CHANNEL: _ClassVar[ProtoServerSettingType]
    ADDITIONAL_B_BOOK_MIN_DELAY: _ClassVar[ProtoServerSettingType]
    ADDITIONAL_B_BOOK_MAX_DELAY: _ClassVar[ProtoServerSettingType]
    IB_REQUEST_AUTO_APPROVE: _ClassVar[ProtoServerSettingType]
    AVAILABLE_TRADING_BOOK: _ClassVar[ProtoServerSettingType]
    MANUAL_DEAL_TIMEOUT_ACTION: _ClassVar[ProtoServerSettingType]

class ProtoManagerPermission(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    ROLE_TRADER_READ: _ClassVar[ProtoManagerPermission]
    ROLE_TRADER_CREATE: _ClassVar[ProtoManagerPermission]
    ROLE_TRADER_EDIT: _ClassVar[ProtoManagerPermission]
    ROLE_TRADER_DELETE: _ClassVar[ProtoManagerPermission]
    ROLE_TRADER_CASHIER: _ClassVar[ProtoManagerPermission]
    ROLE_TRADER_CHANGE_PASSWORD: _ClassVar[ProtoManagerPermission]
    ROLE_TRADER_VIEWALL: _ClassVar[ProtoManagerPermission]
    ROLE_TRADER_PHONE_TRADING: _ClassVar[ProtoManagerPermission]
    ROLE_TRADER_BONUS_CASHIER: _ClassVar[ProtoManagerPermission]
    ROLE_MANAGER_READ: _ClassVar[ProtoManagerPermission]
    ROLE_MANAGER_CREATE: _ClassVar[ProtoManagerPermission]
    ROLE_MANAGER_EDIT: _ClassVar[ProtoManagerPermission]
    ROLE_MANAGER_DELETE: _ClassVar[ProtoManagerPermission]
    ROLE_MANAGER_CHANGE_PASSWORD: _ClassVar[ProtoManagerPermission]
    ROLE_FORCE_TRADING: _ClassVar[ProtoManagerPermission]
    ROLE_GROUP_READ: _ClassVar[ProtoManagerPermission]
    ROLE_GROUP_CREATE: _ClassVar[ProtoManagerPermission]
    ROLE_GROUP_EDIT: _ClassVar[ProtoManagerPermission]
    ROLE_GROUP_DELETE: _ClassVar[ProtoManagerPermission]
    ROLE_GROUPS_SUPERVISOR: _ClassVar[ProtoManagerPermission]
    ROLE_MANAGERS_SUPERVISOR: _ClassVar[ProtoManagerPermission]
    ROLE_PRICE_STREAM_EDIT: _ClassVar[ProtoManagerPermission]
    ROLE_SYMBOL_EDIT: _ClassVar[ProtoManagerPermission]
    ROLE_SETTINGS_READ: _ClassVar[ProtoManagerPermission]
    ROLE_SETTINGS_EDIT: _ClassVar[ProtoManagerPermission]
    ROLE_HISTORICAL_DATA_READ: _ClassVar[ProtoManagerPermission]
    ROLE_HISTORICAL_DATA_IMPORT: _ClassVar[ProtoManagerPermission]
    ROLE_HISTORICAL_DATA_EXPORT: _ClassVar[ProtoManagerPermission]
    ROLE_HISTORICAL_DATA_ADD_BAR: _ClassVar[ProtoManagerPermission]
    ROLE_HISTORICAL_DATA_EDIT_BAR: _ClassVar[ProtoManagerPermission]
    ROLE_HISTORICAL_DATA_DELETE_BAR: _ClassVar[ProtoManagerPermission]
    ROLE_REPORT_READ: _ClassVar[ProtoManagerPermission]
    ROLE_REPORT_EXPORT: _ClassVar[ProtoManagerPermission]
    ROLE_JOURNAL_READ: _ClassVar[ProtoManagerPermission]
    ROLE_JOURNAL_EXPORT: _ClassVar[ProtoManagerPermission]
    ROLE_ORDER_READ: _ClassVar[ProtoManagerPermission]
    ROLE_ORDER_EXPORT: _ClassVar[ProtoManagerPermission]
    ROLE_POSITION_READ: _ClassVar[ProtoManagerPermission]
    ROLE_POSITION_EXPORT: _ClassVar[ProtoManagerPermission]
    ROLE_TRADING_HISTORY_READ: _ClassVar[ProtoManagerPermission]
    ROLE_TRADING_HISTORY_EXPORT: _ClassVar[ProtoManagerPermission]
    ROLE_LIQUIDITY_READ: _ClassVar[ProtoManagerPermission]
    ROLE_LIQUIDITY_EDIT: _ClassVar[ProtoManagerPermission]
    ROLE_EXPOSURE_READ: _ClassVar[ProtoManagerPermission]
    ROLE_INTEGRATION_READ: _ClassVar[ProtoManagerPermission]
    ROLE_ASSET_CLASS_EDIT: _ClassVar[ProtoManagerPermission]
    ROLE_PB_SETTING_READ: _ClassVar[ProtoManagerPermission]
    ROLE_PB_SETTING_WRITE: _ClassVar[ProtoManagerPermission]
    ROLE_PRICE_FILTER_EDIT: _ClassVar[ProtoManagerPermission]
    ROLE_TRADER_INTRODUCING_BROKER: _ClassVar[ProtoManagerPermission]
    ROLE_GIVE_UP_REPORT_READ: _ClassVar[ProtoManagerPermission]
    ROLE_GUI_SETTINGS_EDIT: _ClassVar[ProtoManagerPermission]
    ROLE_REPORT: _ClassVar[ProtoManagerPermission]
    ROLE_DEALING: _ClassVar[ProtoManagerPermission]
    ROLE_ENTITY_BOOK_READ: _ClassVar[ProtoManagerPermission]
    ROLE_FUNNEL_READ: _ClassVar[ProtoManagerPermission]
    ROLE_FUNNEL_EDIT: _ClassVar[ProtoManagerPermission]
    ROLE_HOOK_READ: _ClassVar[ProtoManagerPermission]
    ROLE_HOOK_EDIT: _ClassVar[ProtoManagerPermission]
    ROLE_WITHDRAWAL_REQUEST_READ: _ClassVar[ProtoManagerPermission]
    ROLE_WITHDRAWAL_REQUEST_EDIT: _ClassVar[ProtoManagerPermission]
    ROLE_KYC_READ: _ClassVar[ProtoManagerPermission]
    ROLE_KYC_EDIT: _ClassVar[ProtoManagerPermission]
    ROLE_MARKETING_LINKS_READ: _ClassVar[ProtoManagerPermission]
    ROLE_MARKETING_LINKS_EDIT: _ClassVar[ProtoManagerPermission]
    ROLE_USER_EXPORT: _ClassVar[ProtoManagerPermission]
    ROLE_USER_DELETE: _ClassVar[ProtoManagerPermission]
    ROLE_REGIONS_ADMIN: _ClassVar[ProtoManagerPermission]
    ROLE_COPY_ADMIN: _ClassVar[ProtoManagerPermission]
    ROLE_LIVECHAT: _ClassVar[ProtoManagerPermission]
    ROLE_CTID_NOTIFICATIONS: _ClassVar[ProtoManagerPermission]
    ROLE_PROFILES_EDIT: _ClassVar[ProtoManagerPermission]
    ROLE_MARKETING_SEND_PUSH: _ClassVar[ProtoManagerPermission]
    ROLE_MARKETING_SEND_BLOTTER_MESSAGE: _ClassVar[ProtoManagerPermission]
    ROLE_MANAGER_CHANGE_OWN_PASSWORD: _ClassVar[ProtoManagerPermission]
    ROLE_WHITE_LABELS_SUPERVISOR: _ClassVar[ProtoManagerPermission]
    ROLE_REPORT_FULL_EDIT: _ClassVar[ProtoManagerPermission]
    ROLE_PROP_EDIT: _ClassVar[ProtoManagerPermission]
    ROLE_PROP_READ: _ClassVar[ProtoManagerPermission]

class ProtoExecutionType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    ORDER_ACCEPTED: _ClassVar[ProtoExecutionType]
    ORDER_FILLED: _ClassVar[ProtoExecutionType]
    ORDER_REPLACED: _ClassVar[ProtoExecutionType]
    ORDER_CANCELLED: _ClassVar[ProtoExecutionType]
    ORDER_EXPIRED: _ClassVar[ProtoExecutionType]
    ORDER_REJECTED: _ClassVar[ProtoExecutionType]
    ORDER_CANCEL_REJECTED: _ClassVar[ProtoExecutionType]
    SWAP: _ClassVar[ProtoExecutionType]
    DEPOSIT_WITHDRAW: _ClassVar[ProtoExecutionType]
    ORDER_PARTIAL_FILL: _ClassVar[ProtoExecutionType]
    BONUS_DEPOSIT_WITHDRAW: _ClassVar[ProtoExecutionType]

class ProtoAssetType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    PROTO_FOREX: _ClassVar[ProtoAssetType]
    PROTO_METALS: _ClassVar[ProtoAssetType]
    PROTO_INDICES: _ClassVar[ProtoAssetType]
    PROTO_COMMODITY: _ClassVar[ProtoAssetType]
    PROTO_STOCK: _ClassVar[ProtoAssetType]
    PROTO_CRYPTO: _ClassVar[ProtoAssetType]
    PROTO_OTHER: _ClassVar[ProtoAssetType]

class ProtoDealStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    FILLED: _ClassVar[ProtoDealStatus]
    PARTIALLY_FILLED: _ClassVar[ProtoDealStatus]
    REJECTED: _ClassVar[ProtoDealStatus]
    INTERNALLY_REJECTED: _ClassVar[ProtoDealStatus]
    ERROR: _ClassVar[ProtoDealStatus]
    MISSED: _ClassVar[ProtoDealStatus]

class ProtoDealType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    MARKET_DEAL: _ClassVar[ProtoDealType]
    LIMIT_DEAL: _ClassVar[ProtoDealType]

class ProtoQuoteType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    BID: _ClassVar[ProtoQuoteType]
    ASK: _ClassVar[ProtoQuoteType]

class ProtoManualDealReason(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    MANUAL_DEAL_REASON_ALWAYS_MANUAL: _ClassVar[ProtoManualDealReason]
    MANUAL_DEAL_REASON_VOLUME: _ClassVar[ProtoManualDealReason]
    MANUAL_DEAL_REASON_MAX_GAP_TOLERANCE: _ClassVar[ProtoManualDealReason]
    MANUAL_DEAL_REASON_EMPTY_DOM: _ClassVar[ProtoManualDealReason]

class ProtoRequestStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    NEW: _ClassVar[ProtoRequestStatus]
    APPROVED: _ClassVar[ProtoRequestStatus]
    DECLINED: _ClassVar[ProtoRequestStatus]
    CANCELLED: _ClassVar[ProtoRequestStatus]

class ProtoLimitedRiskMarginCalculationStrategy(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    ACCORDING_TO_LEVERAGE: _ClassVar[ProtoLimitedRiskMarginCalculationStrategy]
    ACCORDING_TO_GSL: _ClassVar[ProtoLimitedRiskMarginCalculationStrategy]
    ACCORDING_TO_GSL_AND_LEVERAGE: _ClassVar[ProtoLimitedRiskMarginCalculationStrategy]

class ProtoManualDealTimeoutAction(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    REJECT_RESET: _ClassVar[ProtoManualDealTimeoutAction]
    EXECUTE: _ClassVar[ProtoManualDealTimeoutAction]

class ProtoBonusOwner(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    MANAGER: _ClassVar[ProtoBonusOwner]
    IB: _ClassVar[ProtoBonusOwner]

class ProtoExecutionPolicy(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    BOOKA: _ClassVar[ProtoExecutionPolicy]
    BOOKB: _ClassVar[ProtoExecutionPolicy]
    BOOKA_WITH_CONDITION: _ClassVar[ProtoExecutionPolicy]

class ProtoTrendbarPeriod(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    M1: _ClassVar[ProtoTrendbarPeriod]
    M2: _ClassVar[ProtoTrendbarPeriod]
    M3: _ClassVar[ProtoTrendbarPeriod]
    M4: _ClassVar[ProtoTrendbarPeriod]
    M5: _ClassVar[ProtoTrendbarPeriod]
    M10: _ClassVar[ProtoTrendbarPeriod]
    M15: _ClassVar[ProtoTrendbarPeriod]
    M30: _ClassVar[ProtoTrendbarPeriod]
    H1: _ClassVar[ProtoTrendbarPeriod]
    H4: _ClassVar[ProtoTrendbarPeriod]
    H12: _ClassVar[ProtoTrendbarPeriod]
    D1: _ClassVar[ProtoTrendbarPeriod]
    W1: _ClassVar[ProtoTrendbarPeriod]
    MN1: _ClassVar[ProtoTrendbarPeriod]

class ProtoTimeframe(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    M_1: _ClassVar[ProtoTimeframe]
    M_2: _ClassVar[ProtoTimeframe]
    M_3: _ClassVar[ProtoTimeframe]
    M_4: _ClassVar[ProtoTimeframe]
    M_5: _ClassVar[ProtoTimeframe]
    M_6: _ClassVar[ProtoTimeframe]
    M_7: _ClassVar[ProtoTimeframe]
    M_8: _ClassVar[ProtoTimeframe]
    M_9: _ClassVar[ProtoTimeframe]
    M_10: _ClassVar[ProtoTimeframe]
    M_15: _ClassVar[ProtoTimeframe]
    M_20: _ClassVar[ProtoTimeframe]
    M_30: _ClassVar[ProtoTimeframe]
    M_45: _ClassVar[ProtoTimeframe]
    H_1: _ClassVar[ProtoTimeframe]
    H_2: _ClassVar[ProtoTimeframe]
    H_3: _ClassVar[ProtoTimeframe]
    H_4: _ClassVar[ProtoTimeframe]
    H_6: _ClassVar[ProtoTimeframe]
    H_8: _ClassVar[ProtoTimeframe]
    H_12: _ClassVar[ProtoTimeframe]
    D_1: _ClassVar[ProtoTimeframe]
    D_2: _ClassVar[ProtoTimeframe]
    D_3: _ClassVar[ProtoTimeframe]
    W_1: _ClassVar[ProtoTimeframe]
    MN_1: _ClassVar[ProtoTimeframe]

class ProtoTrendbarType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    REGULAR_OHLC: _ClassVar[ProtoTrendbarType]
    HEIKIN_ASHI: _ClassVar[ProtoTrendbarType]
PROTO_SPOT_EVENT: ProtoCSPayloadType
PROTO_TRENDBAR_LIST_REQ: ProtoCSPayloadType
PROTO_TRENDBAR_LIST_RES: ProtoCSPayloadType
PROTO_ORDER_ERROR_EVENT: ProtoCSPayloadType
PROTO_VERSION_REQ: ProtoCSPayloadType
PROTO_VERSION_RES: ProtoCSPayloadType
PROTO_MANAGER_BY_ID_REQ: ProtoCSPayloadType
PROTO_MANAGER_BY_ID_RES: ProtoCSPayloadType
PROTO_MANAGER_LIGHT_TRADER_LIST_REQ: ProtoCSPayloadType
PROTO_MANAGER_LIGHT_TRADER_LIST_RES: ProtoCSPayloadType
PROTO_EXECUTION_EVENT: ProtoCSPayloadType
PROTO_MANAGER_AUTH_REQ: ProtoCSPayloadType
PROTO_MANAGER_AUTH_RES: ProtoCSPayloadType
PROTO_CHANGE_TRADER_PASSWORD_REQ: ProtoCSPayloadType
PROTO_CHANGE_TRADER_PASSWORD_RES: ProtoCSPayloadType
PROTO_CHANGE_MANAGER_PASSWORD_REQ: ProtoCSPayloadType
PROTO_CHANGE_MANAGER_PASSWORD_RES: ProtoCSPayloadType
PROTO_CHECK_TRADER_PASSWORD_REQ: ProtoCSPayloadType
PROTO_CHECK_TRADER_PASSWORD_RES: ProtoCSPayloadType
PROTO_CHECK_MANAGER_PASSWORD_REQ: ProtoCSPayloadType
PROTO_CHECK_MANAGER_PASSWORD_RES: ProtoCSPayloadType
PROTO_SERVER_TIME_REQ: ProtoCSPayloadType
PROTO_SERVER_TIME_RES: ProtoCSPayloadType
PROTO_ORDER_DETAILS_REQ: ProtoCSPayloadType
PROTO_ORDER_DETAILS_RES: ProtoCSPayloadType
PROTO_POSITION_MARGIN_CHANGED_EVENT: ProtoCSPayloadType
PROTO_RECALCULATE_ACCOUNT_MARGIN_REQ: ProtoCSPayloadType
PROTO_RECALCULATE_ACCOUNT_MARGIN_RES: ProtoCSPayloadType
PROTO_RECALCULATE_SYMBOL_MARGIN_REQ: ProtoCSPayloadType
PROTO_RECALCULATE_SYMBOL_MARGIN_RES: ProtoCSPayloadType
PROTO_RECALCULATE_DYNAMIC_LEVERAGE_REQ: ProtoCSPayloadType
PROTO_RECALCULATE_DYNAMIC_LEVERAGE_RES: ProtoCSPayloadType
PROTO_MANAGER_BALANCE_TRANSFER_REQ: ProtoCSPayloadType
PROTO_MANAGER_BALANCE_TRANSFER_RES: ProtoCSPayloadType
PROTO_CRUD_SCHEDULE_PROFILE_REQ: ProtoCSPayloadType
PROTO_CRUD_SCHEDULE_PROFILE_RES: ProtoCSPayloadType
PROTO_SCHEDULE_PROFILE_CHANGED_EVENT: ProtoCSPayloadType
PROTO_SCHEDULE_PROFILE_LIST_REQ: ProtoCSPayloadType
PROTO_SCHEDULE_PROFILE_LIST_RES: ProtoCSPayloadType
PROTO_CRUD_COMMISSION_PROFILE_REQ: ProtoCSPayloadType
PROTO_CRUD_COMMISSION_PROFILE_RES: ProtoCSPayloadType
PROTO_COMMISSION_PROFILE_CHANGED_EVENT: ProtoCSPayloadType
PROTO_COMMISSION_PROFILE_LIST_REQ: ProtoCSPayloadType
PROTO_COMMISSION_PROFILE_LIST_RES: ProtoCSPayloadType
PROTO_CRUD_VOLUME_PROFILE_REQ: ProtoCSPayloadType
PROTO_CRUD_VOLUME_PROFILE_RES: ProtoCSPayloadType
PROTO_VOLUME_PROFILE_CHANGED_EVENT: ProtoCSPayloadType
PROTO_VOLUME_PROFILE_LIST_REQ: ProtoCSPayloadType
PROTO_VOLUME_PROFILE_LIST_RES: ProtoCSPayloadType
PROTO_CRUD_EXECUTION_PROFILE_REQ: ProtoCSPayloadType
PROTO_CRUD_EXECUTION_PROFILE_RES: ProtoCSPayloadType
PROTO_EXECUTION_PROFILE_CHANGED_EVENT: ProtoCSPayloadType
PROTO_EXECUTION_PROFILE_LIST_REQ: ProtoCSPayloadType
PROTO_EXECUTION_PROFILE_LIST_RES: ProtoCSPayloadType
PROTO_CRUD_PROTECTION_PROFILE_REQ: ProtoCSPayloadType
PROTO_CRUD_PROTECTION_PROFILE_RES: ProtoCSPayloadType
PROTO_PROTECTION_PROFILE_CHANGED_EVENT: ProtoCSPayloadType
PROTO_PROTECTION_PROFILE_LIST_REQ: ProtoCSPayloadType
PROTO_PROTECTION_PROFILE_LIST_RES: ProtoCSPayloadType
PROTO_CRUD_SWAP_FREE_PROFILE_REQ: ProtoCSPayloadType
PROTO_CRUD_SWAP_FREE_PROFILE_RES: ProtoCSPayloadType
PROTO_SWAP_FREE_PROFILE_CHANGED_EVENT: ProtoCSPayloadType
PROTO_SWAP_FREE_PROFILE_LIST_REQ: ProtoCSPayloadType
PROTO_SWAP_FREE_PROFILE_LIST_RES: ProtoCSPayloadType
PROTO_CRUD_HOLIDAY_REQ: ProtoCSPayloadType
PROTO_CRUD_HOLIDAY_RES: ProtoCSPayloadType
PROTO_HOLIDAY_CHANGED_EVENT: ProtoCSPayloadType
PROTO_HOLIDAY_LIST_REQ: ProtoCSPayloadType
PROTO_HOLIDAY_LIST_RES: ProtoCSPayloadType
PROTO_CRUD_HOLIDAY_PROFILE_REQ: ProtoCSPayloadType
PROTO_CRUD_HOLIDAY_PROFILE_RES: ProtoCSPayloadType
PROTO_HOLIDAY_PROFILE_CHANGED_EVENT: ProtoCSPayloadType
PROTO_TRADER_LIST_REQ: ProtoCSPayloadType
PROTO_TRADER_LIST_RES: ProtoCSPayloadType
PROTO_POSITION_LIST_REQ: ProtoCSPayloadType
PROTO_POSITION_LIST_RES: ProtoCSPayloadType
PROTO_PENDING_ORDER_LIST_REQ: ProtoCSPayloadType
PROTO_PENDING_ORDER_LIST_RES: ProtoCSPayloadType
PROTO_MANAGER_LIST_REQ: ProtoCSPayloadType
PROTO_MANAGER_LIST_RES: ProtoCSPayloadType
PROTO_BALANCE_HISTORY_LIST_REQ: ProtoCSPayloadType
PROTO_BALANCE_HISTORY_LIST_RES: ProtoCSPayloadType
PROTO_EXPOSURE_SYMBOL_LIST_REQ: ProtoCSPayloadType
PROTO_EXPOSURE_SYMBOL_LIST_RES: ProtoCSPayloadType
PROTO_SERVER_SETTINGS_REQ: ProtoCSPayloadType
PROTO_SERVER_SETTINGS_RES: ProtoCSPayloadType
PROTO_PRICE_STREAM_LIST_REQ: ProtoCSPayloadType
PROTO_PRICE_STREAM_LIST_RES: ProtoCSPayloadType
PROTO_LIQUIDITY_FEED_LIST_REQ: ProtoCSPayloadType
PROTO_LIQUIDITY_FEED_LIST_RES: ProtoCSPayloadType
PROTO_MANAGER_DEAL_LIST_REQ: ProtoCSPayloadType
PROTO_MANAGER_DEAL_LIST_RES: ProtoCSPayloadType
PROTO_COUNTRY_LIST_REQ: ProtoCSPayloadType
PROTO_COUNTRY_LIST_RES: ProtoCSPayloadType
PROTO_ASSET_CLASS_LIST_REQ: ProtoCSPayloadType
PROTO_ASSET_CLASS_LIST_RES: ProtoCSPayloadType
PROTO_ORDER_MANAGER_LIST_REQ: ProtoCSPayloadType
PROTO_ORDER_MANAGER_LIST_RES: ProtoCSPayloadType
PROTO_HOLIDAY_PROFILE_LIST_REQ: ProtoCSPayloadType
PROTO_HOLIDAY_PROFILE_LIST_RES: ProtoCSPayloadType
PROTO_MANAGER_DEAL_LIST_BY_POSITION_ID_REQ: ProtoCSPayloadType
PROTO_MANAGER_DEAL_LIST_BY_POSITION_ID_RES: ProtoCSPayloadType
PROTO_MANAGER__ORDER_LIST_BY_POSITION_ID_REQ: ProtoCSPayloadType
PROTO_MANAGER__ORDER_LIST_BY_POSITION_ID_RES: ProtoCSPayloadType
PROTO_SYMBOL_CATEGORY_LIST_REQ: ProtoCSPayloadType
PROTO_SYMBOL_CATEGORY_LIST_RES: ProtoCSPayloadType
PROTO_ASSET_LIST_REQ: ProtoCSPayloadType
PROTO_ASSET_LIST_RES: ProtoCSPayloadType
PROTO_MANAGER_SYMBOL_LIST_REQ: ProtoCSPayloadType
PROTO_MANAGER_SYMBOL_LIST_RES: ProtoCSPayloadType
PROTO_DYNAMIC_LEVERAGE_LIST_REQ: ProtoCSPayloadType
PROTO_DYNAMIC_LEVERAGE_LIST_RES: ProtoCSPayloadType
PROTO_GSL_SCHEDULE_LIST_REQ: ProtoCSPayloadType
PROTO_GSL_SCHEDULE_LIST_RES: ProtoCSPayloadType
PROTO_LIGHT_GROUP_LIST_REQ: ProtoCSPayloadType
PROTO_LIGHT_GROUP_LIST_RES: ProtoCSPayloadType
PROTO_GROUP_BY_ID_REQ: ProtoCSPayloadType
PROTO_GROUP_BY_ID_RES: ProtoCSPayloadType
PROTO_LIQUIDITY_FEED_SYMBOL_LIST_REQ: ProtoCSPayloadType
PROTO_LIQUIDITY_FEED_SYMBOL_LIST_RES: ProtoCSPayloadType
PROTO_LIGHT_SWAP_AND_DIVIDEND_PROFILE_LIST_REQ: ProtoCSPayloadType
PROTO_LIGHT_SWAP_AND_DIVIDEND_PROFILE_LIST_RES: ProtoCSPayloadType
PROTO_SWAP_AND_DIVIDEND_PROFILE_BY_ID_REQ: ProtoCSPayloadType
PROTO_SWAP_AND_DIVIDEND_PROFILE_BY_ID_RES: ProtoCSPayloadType
PROTO_CRUD_TRADER_REQ: ProtoCSPayloadType
PROTO_CRUD_TRADER_RES: ProtoCSPayloadType
PROTO_TRADER_CHANGED_EVENT: ProtoCSPayloadType
PROTO_CRUD_GROUP_REQ: ProtoCSPayloadType
PROTO_CRUD_GROUP_RES: ProtoCSPayloadType
PROTO_GROUP_CHANGED_EVENT: ProtoCSPayloadType
PROTO_CRUD_SYMBOL_REQ: ProtoCSPayloadType
PROTO_CRUD_SYMBOL_RES: ProtoCSPayloadType
PROTO_CRUD_MANAGER_REQ: ProtoCSPayloadType
PROTO_CRUD_MANAGER_RES: ProtoCSPayloadType
PROTO_MANAGER_CHANGED_EVENT: ProtoCSPayloadType
PROTO_CRUD_SWAP_AND_DIVIDEND_PROFILE_REQ: ProtoCSPayloadType
PROTO_CRUD_SWAP_AND_DIVIDEND_PROFILE_RES: ProtoCSPayloadType
PROTO_SWAP_AND_DIVIDEND_PROFILE_CHANGED_EVENT: ProtoCSPayloadType
PROTO_UPDATE_SERVER_SETTINGS_REQ: ProtoCSPayloadType
PROTO_UPDATE_SERVER_SETTINGS_RES: ProtoCSPayloadType
PROTO_SERVER_SETTINGS_CHANGED_EVENT: ProtoCSPayloadType
PROTO_CHANGE_BALANCE_REQ: ProtoCSPayloadType
PROTO_CHANGE_BALANCE_RES: ProtoCSPayloadType
PROTO_PRICE_STREAM_CREATE_REQ: ProtoCSPayloadType
PROTO_PRICE_STREAM_CREATE_RES: ProtoCSPayloadType
PROTO_PRICE_STREAM_DELETE_REQ: ProtoCSPayloadType
PROTO_PRICE_STREAM_DELETE_RES: ProtoCSPayloadType
PROTO_PRICE_STREAM_UPDATE_REQ: ProtoCSPayloadType
PROTO_PRICE_STREAM_UPDATE_RES: ProtoCSPayloadType
PROTO_PRICE_STREAM_CHANGED_EVENT: ProtoCSPayloadType
PROTO_CRUD_ASSET_REQ: ProtoCSPayloadType
PROTO_CRUD_ASSET_RES: ProtoCSPayloadType
PROTO_ASSET_CHANGED_EVENT: ProtoCSPayloadType
PROTO_CRUD_LIQUIDITY_FEED_SYMBOL_REQ: ProtoCSPayloadType
PROTO_CRUD_LIQUIDITY_FEED_SYMBOL_RES: ProtoCSPayloadType
PROTO_LIQUIDITY_FEED_SYMBOL_CHANGED_EVENT: ProtoCSPayloadType
PROTO_INSERT_TRENDBAR_REQ: ProtoCSPayloadType
PROTO_INSERT_TRENDBAR_RES: ProtoCSPayloadType
PROTO_MANAGER_SYMBOL_CHANGED_EVENT: ProtoCSPayloadType
PROTO_CRUD_DYNAMIC_LEVERAGE_REQ: ProtoCSPayloadType
PROTO_CRUD_DYNAMIC_LEVERAGE_RES: ProtoCSPayloadType
PROTO_DYNAMIC_LEVERAGE_CHANGED_EVENT: ProtoCSPayloadType
PROTO_TRADER_PERMISSION_LOSE_EVENT: ProtoCSPayloadType
PROTO_CRUD_GSL_SCHEDULE_REQ: ProtoCSPayloadType
PROTO_CRUD_GSL_SCHEDULE_RES: ProtoCSPayloadType
PROTO_GSL_SCHEDULE_CHANGED_EVENT: ProtoCSPayloadType
PROTO_CREATE_SYMBOL_REQ: ProtoCSPayloadType
PROTO_CREATE_SYMBOL_RES: ProtoCSPayloadType
PROTO_SYMBOL_ARCHIVED_EVENT: ProtoCSPayloadType
PROTO_SYMBOL_RESTORED_EVENT: ProtoCSPayloadType
PROTO_CRUD_TRADE_NOTIFICATION_PROFILE_REQ: ProtoCSPayloadType
PROTO_CRUD_TRADE_NOTIFICATION_PROFILE_RES: ProtoCSPayloadType
PROTO_CRUD_TRADE_NOTIFICATION_PROFILE_CHANGED_EVENT: ProtoCSPayloadType
PROTO_CRUD_TRADE_NOTIFICATION_PROFILE_LIST_REQ: ProtoCSPayloadType
PROTO_CRUD_TRADE_NOTIFICATION_PROFILE_LIST_RES: ProtoCSPayloadType
PROTO_DELETE_TRENDBAR_REQ: ProtoCSPayloadType
PROTO_DELETE_TRENDBAR_RES: ProtoCSPayloadType
PROTO_SUBSCRIBE_SPOT_QUOTES_REQ: ProtoCSPayloadType
PROTO_SUBSCRIBE_SPOT_QUOTES_RES: ProtoCSPayloadType
PROTO_UNSUBSCRIBE_SPOT_QUOTES_REQ: ProtoCSPayloadType
PROTO_UNSUBSCRIBE_SPOT_QUOTES_RES: ProtoCSPayloadType
PROTO_TRADER_BY_ID_REQ: ProtoCSPayloadType
PROTO_TRADER_BY_ID_RES: ProtoCSPayloadType
PROTO_MANAGER_GET_DEAL_REQ: ProtoCSPayloadType
PROTO_MANAGER_GET_DEAL_RES: ProtoCSPayloadType
PROTO_MANAGER_CLOSED_POSITION_LIST_REQ: ProtoCSPayloadType
PROTO_MANAGER_CLOSED_POSITION_LIST_RES: ProtoCSPayloadType
PROTO_TRADER_LOGON_EVENT: ProtoCSPayloadType
PROTO_TRADER_LOGOUT_EVENT: ProtoCSPayloadType
PROTO_MANAGER_NEW_ORDER_REQ: ProtoCSPayloadType
PROTO_MANAGER_AMEND_ORDER_REQ: ProtoCSPayloadType
PROTO_MANAGER_CANCEL_ORDER_REQ: ProtoCSPayloadType
PROTO_MANAGER_AMEND_POSITION_REQ: ProtoCSPayloadType
PROTO_MANAGER_CLOSE_POSITION_REQ: ProtoCSPayloadType
PROTO_REBUILD_TRENDBARS_REQ: ProtoCSPayloadType
PROTO_REBUILD_TRENDBARS_RES: ProtoCSPayloadType
PROTO_POSITION_DETAILS_LITE_REQ: ProtoCSPayloadType
PROTO_POSITION_DETAILS_LITE_RES: ProtoCSPayloadType
PROTO_MANAGER_CHANGE_BONUS_REQ: ProtoCSPayloadType
PROTO_MANAGER_CHANGE_BONUS_RES: ProtoCSPayloadType
PROTO_BONUS_HISTORY_LIST_REQ: ProtoCSPayloadType
PROTO_BONUS_HISTORY_LIST_RES: ProtoCSPayloadType
PROTO_LIQUIDITY_FEED_STATUS_REQ: ProtoCSPayloadType
PROTO_LIQUIDITY_FEED_STATUS_RES: ProtoCSPayloadType
PROTO_DEALING_SETTINGS_REQ: ProtoCSPayloadType
PROTO_DEALING_SETTINGS_RES: ProtoCSPayloadType
PROTO_UPDATE_DEALING_SETTINGS_REQ: ProtoCSPayloadType
PROTO_UPDATE_DEALING_SETTINGS_RES: ProtoCSPayloadType
PROTO_NEW_MANUAL_DEAL_EVENT: ProtoCSPayloadType
PROTO_MANUAL_DEAL_LIST_REQ: ProtoCSPayloadType
PROTO_MANUAL_DEAL_LIST_RES: ProtoCSPayloadType
PROTO_MANUAL_DEAL_CLAIM_REQ: ProtoCSPayloadType
PROTO_MANUAL_DEAL_CLAIM_RES: ProtoCSPayloadType
PROTO_MANUAL_DEAL_CLAIMED_EVENT: ProtoCSPayloadType
PROTO_MANUAL_DEAL_UNCLAIM_REQ: ProtoCSPayloadType
PROTO_MANUAL_DEAL_UNCLAIM_RES: ProtoCSPayloadType
PROTO_MANUAL_DEAL_UNCLAIMED_EVENT: ProtoCSPayloadType
PROTO_MANUAL_DEAL_RESET_REQ: ProtoCSPayloadType
PROTO_MANUAL_DEAL_RESET_RES: ProtoCSPayloadType
PROTO_MANUAL_DEAL_REJECT_REQ: ProtoCSPayloadType
PROTO_MANUAL_DEAL_REJECT_RES: ProtoCSPayloadType
PROTO_MANUAL_DEAL_EXECUTE_REQ: ProtoCSPayloadType
PROTO_MANUAL_DEAL_EXECUTE_RES: ProtoCSPayloadType
PROTO_MANUAL_DEAL_PROCESSED_EVENT: ProtoCSPayloadType
PROTO_DEALER_NEW_ORDER_REQ: ProtoCSPayloadType
PROTO_DEALER_AMEND_ORDER_REQ: ProtoCSPayloadType
PROTO_DEALER_CANCEL_ORDER_REQ: ProtoCSPayloadType
PROTO_DEALER_AMEND_POSITION_REQ: ProtoCSPayloadType
PROTO_DEALER_CLOSE_POSITION_REQ: ProtoCSPayloadType
PROTO_DEALING_SETTINGS_UPDATED_EVENT: ProtoCSPayloadType
PROTO_ASSET_CLASS_CHANGED_EVENT: ProtoCSPayloadType
PROTO_ASSET_CLASS_DELETED_EVENT: ProtoCSPayloadType
PROTO_SYMBOL_CATEGORY_CHANGED_EVENT: ProtoCSPayloadType
PROTO_SYMBOL_CATEGORY_DELETED_EVENT: ProtoCSPayloadType
PROTO_MANAGER_GET_AUTH_TOKEN_REQ: ProtoCSPayloadType
PROTO_MANAGER_GET_AUTH_TOKEN_RES: ProtoCSPayloadType
PROTO_GET_ORDER_ACTION_IP_REQ: ProtoCSPayloadType
PROTO_GET_ORDER_ACTION_IP_RES: ProtoCSPayloadType
PROTO_SYMBOLS_FOR_CONVERSION_REQ: ProtoCSPayloadType
PROTO_SYMBOLS_FOR_CONVERSION_RES: ProtoCSPayloadType
PROTO_FORCE_CLOSE_POSITION_REQ: ProtoCSPayloadType
PROTO_FORCE_OPEN_POSITION_REQ: ProtoCSPayloadType
PROTO_CRUD_MAX_AUTO_EXECUTION_SIZE_PROFILE_REQ: ProtoCSPayloadType
PROTO_CRUD_MAX_AUTO_EXECUTION_SIZE_PROFILE_RES: ProtoCSPayloadType
PROTO_CRUD_MAX_AUTO_EXECUTION_SIZE_PROFILE_CHANGED_EVENT: ProtoCSPayloadType
PROTO_CRUD_MAX_AUTO_EXECUTION_SIZE_PROFILE_LIST_REQ: ProtoCSPayloadType
PROTO_CRUD_MAX_AUTO_EXECUTION_SIZE_PROFILE_LIST_RES: ProtoCSPayloadType
PROTO_HELLO_EVENT: ProtoCSPayloadType
NOT_ENOUGH_MONEY: ProtoCSErrorCode
NOT_ENOUGH_RIGHTS: ProtoCSErrorCode
AUTHENTICATION_FAILED: ProtoCSErrorCode
POSITION_NOT_FOUND: ProtoCSErrorCode
POSITION_LOCKED: ProtoCSErrorCode
CHANGE_BALANCE_BAD_AMOUNT: ProtoCSErrorCode
NO_QUOTES: ProtoCSErrorCode
TRADING_DISABLED: ProtoCSErrorCode
TRADING_NOT_ALLOWED: ProtoCSErrorCode
TRADING_BAD_VOLUME: ProtoCSErrorCode
TRADER_NOT_FOUND: ProtoCSErrorCode
TRADER_GROUP_NOT_FOUND: ProtoCSErrorCode
RECONCILIATION_IN_PROGRESS: ProtoCSErrorCode
ALREADY_LOGGED_IN: ProtoCSErrorCode
TOO_MANY_POSITIONS: ProtoCSErrorCode
ORDER_NOT_FOUND: ProtoCSErrorCode
TRADING_BAD_STOPS: ProtoCSErrorCode
ALREADY_DELETED: ProtoCSErrorCode
WRONG_LEVERAGE: ProtoCSErrorCode
TRADING_BAD_EXPIRATION_DATE: ProtoCSErrorCode
ALREADY_SUBSCRIBED: ProtoCSErrorCode
REQUEST_FREQUENCY_EXCEEDED: ProtoCSErrorCode
POSITION_NOT_OPEN: ProtoCSErrorCode
WRONG_TIME_SEQUENCE: ProtoCSErrorCode
FORBID_WITH_TRADING_ENABLED: ProtoCSErrorCode
INCORRECT_POSITION_ID: ProtoCSErrorCode
TRADER_HAS_POSITIONS: ProtoCSErrorCode
UNKNOWN_LIQIDITY_FEED: ProtoCSErrorCode
ASSET_CLASS_ALREADY_EXIST: ProtoCSErrorCode
ASSET_CLASS_IS_NOT_EMPTY: ProtoCSErrorCode
TRADING_BAD_PRICES: ProtoCSErrorCode
UNABLE_TO_FORWARD_COMMAND: ProtoCSErrorCode
UNKNOWN_SYMBOL: ProtoCSErrorCode
INCORRECT_BOUNDARIES: ProtoCSErrorCode
SYMBOL_NOT_FOUND: ProtoCSErrorCode
DEAL_NOT_FOUND: ProtoCSErrorCode
POSITION_CONCURRENT_CHANGE: ProtoCSErrorCode
NOT_INTRODUCING_BROKER: ProtoCSErrorCode
INTRODUCING_BROKER_CYCLE: ProtoCSErrorCode
UNABLE_TO_CANCEL_ORDER: ProtoCSErrorCode
UNABLE_TO_AMEND_ORDER: ProtoCSErrorCode
UNKNOWN_DEPOSIT_CURRENCY: ProtoCSErrorCode
DEPOSIT_CURRENCY_NOT_ALLOWED: ProtoCSErrorCode
SHORT_SELLING_NOT_ALLOWED: ProtoCSErrorCode
CHANGE_BONUS_BAD_AMOUNT: ProtoCSErrorCode
SERVER_IS_UNDER_MAINTENANCE: ProtoCSErrorCode
TRADING_BAD_STAKE: ProtoCSErrorCode
GUI_SETTINGS_NOT_FOUND: ProtoCSErrorCode
PROTECTION_IS_TOO_CLOSE_TO_MARKET: ProtoCSErrorCode
ORDER_TYPE_NOT_ALLOWED: ProtoCSErrorCode
INVALID_DATA: ProtoCSErrorCode
NO_SUCH_LOGIN: ProtoCSErrorCode
MAX_EXPOSURE_REACHED: ProtoCSErrorCode
PENDING_EXECUTION: ProtoCSErrorCode
FORBID_WITH_SUBSCRIPTION_ENABLED: ProtoCSErrorCode
NOT_SUBSCRIBED_TO_SPOTS: ProtoCSErrorCode
DAILY_EQUITY_NOT_FOUND: ProtoCSErrorCode
STRATEGY_NOT_FOUND: ProtoCSErrorCode
SYMBOL_NAME_ALREADY_EXIST: ProtoCSErrorCode
HIDDEN_HISTORY: ProtoCSErrorCode
OPERATION_NOT_ALLOWED: ProtoCSErrorCode
CHANNEL_IS_BLOCKED: ProtoCSErrorCode
NOT_SUBSCRIBED_TO_DEPTHS: ProtoCSErrorCode
SQA_NOT_ACTIVATED: ProtoCSErrorCode
SQA_ALREADY_ACTIVATED: ProtoCSErrorCode
CONNECTIONS_LIMIT_EXCEEDED: ProtoCSErrorCode
WORSE_GSL_NOT_ALLOWED: ProtoCSErrorCode
SYMBOL_HAS_HOLIDAY: ProtoCSErrorCode
RESERVED_3: ProtoCSErrorCode
RESERVED_4: ProtoCSErrorCode
RESERVED_5: ProtoCSErrorCode
RET_OK: ProtoResultCode
RET_OK_NONE: ProtoResultCode
RET_ERROR: ProtoResultCode
RET_INVALID_DATA: ProtoResultCode
RET_TECH_PROBLEM: ProtoResultCode
RET_OLD_VERSION: ProtoResultCode
RET_NO_CONNECT: ProtoResultCode
RET_NOT_ENOUGH_RIGHTS: ProtoResultCode
RET_TOO_FREQUENT: ProtoResultCode
RET_MALFUNCTION: ProtoResultCode
RET_GENERATE_KEY: ProtoResultCode
RET_SECURITY_SESSION: ProtoResultCode
RET_NO_SUCH_LOGIN: ProtoResultCode
RET_ACCOUNT_DISABLED: ProtoResultCode
RET_BAD_ACCOUNT_INFO: ProtoResultCode
RET_PUBLIC_KEY_MISSING: ProtoResultCode
RET_TRADE_TIMEOUT: ProtoResultCode
RET_TRADE_BAD_PRICES: ProtoResultCode
RET_TRADE_BAD_STOPS: ProtoResultCode
RET_TRADE_BAD_VOLUME: ProtoResultCode
RET_TRADE_MARKET_CLOSED: ProtoResultCode
RET_TRADE_DISABLE: ProtoResultCode
RET_TRADE_NO_MONEY: ProtoResultCode
RET_TRADE_PRICE_CHANGED: ProtoResultCode
RET_TRADE_BROKER_BUSY: ProtoResultCode
RET_TRADE_REQUOTE: ProtoResultCode
RET_TRADE_ORDER_LOCKED: ProtoResultCode
RET_TRADE_LONG_ONLY: ProtoResultCode
RET_TRADE_TOO_MANY_REQ: ProtoResultCode
RET_TRADE_ACCEPTED: ProtoResultCode
RET_TRADE_PROCESS: ProtoResultCode
RET_TRADE_USER_CANCEL: ProtoResultCode
RET_TRADE_MODIFY_DENIED: ProtoResultCode
RET_TRADE_CONTEXT_BUSY: ProtoResultCode
RET_TRADE_EXPIRATION_DENIED: ProtoResultCode
RET_TRADE_TOO_MANY_ORDERS: ProtoResultCode
RET_TRADE_HEDGE_PROHIBITED: ProtoResultCode
RET_TRADE_MAX_EXPOSURE_REACHED: ProtoResultCode
RET_PENDING_EXECUTION: ProtoResultCode
RET_FORBID_WITH_SUBSCRIPTION_ENABLED: ProtoResultCode
RET_NOT_SUBSCRIBED_TO_SPOTS: ProtoResultCode
RET_DAILY_EQUITY_NOT_FOUND: ProtoResultCode
RET_STRATEGY_NOT_FOUND: ProtoResultCode
RET_NOT_SUBSCRIBED_TO_DEPTHS: ProtoResultCode
RET_RESERVED_1: ProtoResultCode
RET_RESERVED_2: ProtoResultCode
RET_RESERVED_3: ProtoResultCode
ACTION_CREATE_STOP_LOSS_TAKE_PROFIT: ProtoActionType
ACTION_AMEND_STOP_LOSS_TAKE_PROFIT: ProtoActionType
ACTION_CANCEL_STOP_LOSS_TAKE_PROFIT: ProtoActionType
ACTION_CREATE_CLOSING_ORDER: ProtoActionType
ACTION_CREATE_ORDER: ProtoActionType
ACTION_CANCEL_PENDING_ORDER: ProtoActionType
ACTION_AMEND_OPEN_PENDING_ORDER: ProtoActionType
ACTION_CREATE_OCO_LINK: ProtoActionType
ACTION_CANCEL_OCO_LINK: ProtoActionType
ACTION_PENDING: ProtoActionStatus
ACTION_STARTED: ProtoActionStatus
ACTION_PASSED: ProtoActionStatus
ACTION_FAILED: ProtoActionStatus
ACTION_ERROR: ProtoActionStatus
BALANCE_DEPOSIT: ProtoChangeBalanceType
BALANCE_WITHDRAW: ProtoChangeBalanceType
BALANCE_CLOSE_POSITION: ProtoChangeBalanceType
BALANCE_DEPOSIT_STRATEGY_COMMISSION_INNER: ProtoChangeBalanceType
BALANCE_WITHDRAW_STRATEGY_COMMISSION_INNER: ProtoChangeBalanceType
BALANCE_DEPOSIT_IB_COMMISSIONS: ProtoChangeBalanceType
BALANCE_WITHDRAW_IB_SHARED_PERCENTAGE: ProtoChangeBalanceType
BALANCE_DEPOSIT_IB_SHARED_PERCENTAGE_FROM_SUB_IB: ProtoChangeBalanceType
BALANCE_DEPOSIT_IB_SHARED_PERCENTAGE_FROM_BROKER: ProtoChangeBalanceType
BALANCE_DEPOSIT_REBATE: ProtoChangeBalanceType
BALANCE_WITHDRAW_REBATE: ProtoChangeBalanceType
BALANCE_DEPOSIT_STRATEGY_COMMISSION_OUTER: ProtoChangeBalanceType
BALANCE_WITHDRAW_STRATEGY_COMMISSION_OUTER: ProtoChangeBalanceType
BALANCE_WITHDRAW_BONUS_COMPENSATION: ProtoChangeBalanceType
BALANCE_WITHDRAW_IB_SHARED_PERCENTAGE_TO_BROKER: ProtoChangeBalanceType
BALANCE_DEPOSIT_DIVIDENDS: ProtoChangeBalanceType
BALANCE_WITHDRAW_DIVIDENDS: ProtoChangeBalanceType
BALANCE_WITHDRAW_GSL_CHARGE: ProtoChangeBalanceType
BALANCE_WITHDRAW_ROLLOVER: ProtoChangeBalanceType
BALANCE_DEPOSIT_NONWITHDRAWABLE_BONUS: ProtoChangeBalanceType
BALANCE_WITHDRAW_NONWITHDRAWABLE_BONUS: ProtoChangeBalanceType
BALANCE_DEPOSIT_SWAP: ProtoChangeBalanceType
BALANCE_WITHDRAW_SWAP: ProtoChangeBalanceType
BALANCE_WITHDRAW_INVESTMENT_TO_STRATEGY: ProtoChangeBalanceType
BALANCE_DEPOSIT_FROM_INVESTOR: ProtoChangeBalanceType
BALANCE_DEPOSIT_RETURNED_INVESTMENT: ProtoChangeBalanceType
BALANCE_WITHDRAW_BY_INVESTOR: ProtoChangeBalanceType
BALANCE_DEPOSIT_MANAGEMENT_FEE: ProtoChangeBalanceType
BALANCE_WITHDRAW_MANAGEMENT_FEE: ProtoChangeBalanceType
BALANCE_DEPOSIT_PERFORMANCE_FEE: ProtoChangeBalanceType
BALANCE_WITHDRAW_FOR_SUBACCOUNT: ProtoChangeBalanceType
BALANCE_DEPOSIT_TO_SUBACCOUNT: ProtoChangeBalanceType
BALANCE_WITHDRAW_FROM_SUBACCOUNT: ProtoChangeBalanceType
BALANCE_DEPOSIT_FROM_SUBACCOUNT: ProtoChangeBalanceType
BALANCE_WITHDRAW_COPY_FEE: ProtoChangeBalanceType
BALANCE_WITHDRAW_INACTIVITY_FEE: ProtoChangeBalanceType
BALANCE_DEPOSIT_TRANSFER: ProtoChangeBalanceType
BALANCE_WITHDRAW_TRANSFER: ProtoChangeBalanceType
BALANCE_DEPOSIT_CONVERTED_BONUS: ProtoChangeBalanceType
BALANCE_DEPOSIT_NEGATIVE_BALANCE_PROTECTION: ProtoChangeBalanceType
BALANCE_RESERVED_1: ProtoChangeBalanceType
BALANCE_RESERVED_2: ProtoChangeBalanceType
BALANCE_RESERVED_3: ProtoChangeBalanceType
BONUS_DEPOSIT: ProtoChangeBonusType
BONUS_WITHDRAW: ProtoChangeBonusType
POSITION_STATUS_OPEN: ProtoPositionStatus
POSITION_STATUS_CLOSED: ProtoPositionStatus
POSITION_STATUS_CREATED: ProtoPositionStatus
POSITION_STATUS_ERROR: ProtoPositionStatus
BUY: ProtoTradeSide
SELL: ProtoTradeSide
MARKET: ProtoOrderType
LIMIT: ProtoOrderType
STOP: ProtoOrderType
STOP_LOSS_TAKE_PROFIT: ProtoOrderType
MARKET_RANGE: ProtoOrderType
STOP_LIMIT: ProtoOrderType
GOOD_TILL_DATE: ProtoTimeInForce
GOOD_TILL_CANCEL: ProtoTimeInForce
IMMEDIATE_OR_CANCEL: ProtoTimeInForce
FILL_OR_KILL: ProtoTimeInForce
MARKET_ON_OPEN: ProtoTimeInForce
ORDER_STATUS_ACCEPTED: ProtoOrderStatus
ORDER_STATUS_FILLED: ProtoOrderStatus
ORDER_STATUS_REJECTED: ProtoOrderStatus
ORDER_STATUS_EXPIRED: ProtoOrderStatus
ORDER_STATUS_CANCELLED: ProtoOrderStatus
ORDER_STATUS_RESERVED: ProtoOrderStatus
TRADE: ProtoOrderTriggerMethod
OPPOSITE: ProtoOrderTriggerMethod
DOUBLE_TRADE: ProtoOrderTriggerMethod
DOUBLE_OPPOSITE: ProtoOrderTriggerMethod
HEDGED: ProtoAccountType
NETTED: ProtoAccountType
SPREAD_BETTING: ProtoAccountType
MAX: ProtoTotalMarginCalculationType
SUM: ProtoTotalMarginCalculationType
NET: ProtoTotalMarginCalculationType
FULL_ACCESS: ProtoAccessRights
CLOSE_ONLY: ProtoAccessRights
NO_TRADING: ProtoAccessRights
NO_LOGIN: ProtoAccessRights
DISABLED: ProtoGSLExecutionPolicy
ENABLED_DECLINE_IF_A_BOOK: ProtoGSLExecutionPolicy
ENABLED_FORCE_B_BOOK: ProtoGSLExecutionPolicy
ENABLED_EXECUTE_INTO_SYMBOL_BOOK: ProtoGSLExecutionPolicy
SYMBOL_BOOK_TYPE_BOOK_A: ProtoSymbolBookType
SYMBOL_BOOK_TYPE_BOOK_B: ProtoSymbolBookType
USD_PER_MILLION_USD: ProtoCommissionType
USD_PER_LOT: ProtoCommissionType
PERCENTAGE_OF_VALUE: ProtoCommissionType
QUOTE_CCY_PER_LOT: ProtoCommissionType
ENABLED: ProtoTradingMode
DISABLED_WITHOUT_PENDINGS_EXECUTION: ProtoTradingMode
DISABLED_WITH_PENDINGS_EXECUTION: ProtoTradingMode
CLOSE_ONLY_MODE: ProtoTradingMode
PIPS: ProtoSwapCalculationType
PERCENTAGE: ProtoSwapCalculationType
NONE: ProtoDayOfWeek
MONDAY: ProtoDayOfWeek
TUESDAY: ProtoDayOfWeek
WEDNESDAY: ProtoDayOfWeek
THURSDAY: ProtoDayOfWeek
FRIDAY: ProtoDayOfWeek
SATURDAY: ProtoDayOfWeek
SUNDAY: ProtoDayOfWeek
CURRENCY: ProtoMinCommissionType
QUOTE_CURRENCY: ProtoMinCommissionType
BOOK_A: ProtoBookType
BOOK_B: ProtoBookType
ALL_BOOKS_REQUEST: ProtoBookRequestType
BOOK_A_REQUEST: ProtoBookRequestType
BOOK_B_REQUEST: ProtoBookRequestType
SYMBOL_DISTANCE_IN_POINTS: ProtoSymbolDistanceType
SYMBOL_DISTANCE_IN_PERCENTAGE: ProtoSymbolDistanceType
PROTO_CREATE: ProtoCrudOperation
PROTO_UPDATE: ProtoCrudOperation
PROTO_DELETE: ProtoCrudOperation
PROTO_UPDATE_DIFF: ProtoCrudOperation
END_OF_DAY_TIME: ProtoServerSettingType
BOOK_B_ORDER_FILLING_STRATEGY: ProtoServerSettingType
PRICE_FILTERING_ENABLED: ProtoServerSettingType
DEPTH_THROTTLING_INTERVAL: ProtoServerSettingType
DEPTH_THROTTLING_ENABLED: ProtoServerSettingType
LIFETIME: ProtoServerSettingType
METHOD_OF_LIFETIME_CALCULATION: ProtoServerSettingType
EVERYONE_IS_IB: ProtoServerSettingType
ALWAYS_MANUAL_ENABLED: ProtoServerSettingType
MIN_GAP_TOLERANCE: ProtoServerSettingType
MAX_GAP_TOLERANCE: ProtoServerSettingType
MANUAL_DEAL_TIMEOUT: ProtoServerSettingType
EOD_REPORT_TIME: ProtoServerSettingType
MARGIN_RECALCULATION_TYPE: ProtoServerSettingType
ADDITIONAL_B_BOOK_DELAY_CHANNEL: ProtoServerSettingType
ADDITIONAL_B_BOOK_MIN_DELAY: ProtoServerSettingType
ADDITIONAL_B_BOOK_MAX_DELAY: ProtoServerSettingType
IB_REQUEST_AUTO_APPROVE: ProtoServerSettingType
AVAILABLE_TRADING_BOOK: ProtoServerSettingType
MANUAL_DEAL_TIMEOUT_ACTION: ProtoServerSettingType
ROLE_TRADER_READ: ProtoManagerPermission
ROLE_TRADER_CREATE: ProtoManagerPermission
ROLE_TRADER_EDIT: ProtoManagerPermission
ROLE_TRADER_DELETE: ProtoManagerPermission
ROLE_TRADER_CASHIER: ProtoManagerPermission
ROLE_TRADER_CHANGE_PASSWORD: ProtoManagerPermission
ROLE_TRADER_VIEWALL: ProtoManagerPermission
ROLE_TRADER_PHONE_TRADING: ProtoManagerPermission
ROLE_TRADER_BONUS_CASHIER: ProtoManagerPermission
ROLE_MANAGER_READ: ProtoManagerPermission
ROLE_MANAGER_CREATE: ProtoManagerPermission
ROLE_MANAGER_EDIT: ProtoManagerPermission
ROLE_MANAGER_DELETE: ProtoManagerPermission
ROLE_MANAGER_CHANGE_PASSWORD: ProtoManagerPermission
ROLE_FORCE_TRADING: ProtoManagerPermission
ROLE_GROUP_READ: ProtoManagerPermission
ROLE_GROUP_CREATE: ProtoManagerPermission
ROLE_GROUP_EDIT: ProtoManagerPermission
ROLE_GROUP_DELETE: ProtoManagerPermission
ROLE_GROUPS_SUPERVISOR: ProtoManagerPermission
ROLE_MANAGERS_SUPERVISOR: ProtoManagerPermission
ROLE_PRICE_STREAM_EDIT: ProtoManagerPermission
ROLE_SYMBOL_EDIT: ProtoManagerPermission
ROLE_SETTINGS_READ: ProtoManagerPermission
ROLE_SETTINGS_EDIT: ProtoManagerPermission
ROLE_HISTORICAL_DATA_READ: ProtoManagerPermission
ROLE_HISTORICAL_DATA_IMPORT: ProtoManagerPermission
ROLE_HISTORICAL_DATA_EXPORT: ProtoManagerPermission
ROLE_HISTORICAL_DATA_ADD_BAR: ProtoManagerPermission
ROLE_HISTORICAL_DATA_EDIT_BAR: ProtoManagerPermission
ROLE_HISTORICAL_DATA_DELETE_BAR: ProtoManagerPermission
ROLE_REPORT_READ: ProtoManagerPermission
ROLE_REPORT_EXPORT: ProtoManagerPermission
ROLE_JOURNAL_READ: ProtoManagerPermission
ROLE_JOURNAL_EXPORT: ProtoManagerPermission
ROLE_ORDER_READ: ProtoManagerPermission
ROLE_ORDER_EXPORT: ProtoManagerPermission
ROLE_POSITION_READ: ProtoManagerPermission
ROLE_POSITION_EXPORT: ProtoManagerPermission
ROLE_TRADING_HISTORY_READ: ProtoManagerPermission
ROLE_TRADING_HISTORY_EXPORT: ProtoManagerPermission
ROLE_LIQUIDITY_READ: ProtoManagerPermission
ROLE_LIQUIDITY_EDIT: ProtoManagerPermission
ROLE_EXPOSURE_READ: ProtoManagerPermission
ROLE_INTEGRATION_READ: ProtoManagerPermission
ROLE_ASSET_CLASS_EDIT: ProtoManagerPermission
ROLE_PB_SETTING_READ: ProtoManagerPermission
ROLE_PB_SETTING_WRITE: ProtoManagerPermission
ROLE_PRICE_FILTER_EDIT: ProtoManagerPermission
ROLE_TRADER_INTRODUCING_BROKER: ProtoManagerPermission
ROLE_GIVE_UP_REPORT_READ: ProtoManagerPermission
ROLE_GUI_SETTINGS_EDIT: ProtoManagerPermission
ROLE_REPORT: ProtoManagerPermission
ROLE_DEALING: ProtoManagerPermission
ROLE_ENTITY_BOOK_READ: ProtoManagerPermission
ROLE_FUNNEL_READ: ProtoManagerPermission
ROLE_FUNNEL_EDIT: ProtoManagerPermission
ROLE_HOOK_READ: ProtoManagerPermission
ROLE_HOOK_EDIT: ProtoManagerPermission
ROLE_WITHDRAWAL_REQUEST_READ: ProtoManagerPermission
ROLE_WITHDRAWAL_REQUEST_EDIT: ProtoManagerPermission
ROLE_KYC_READ: ProtoManagerPermission
ROLE_KYC_EDIT: ProtoManagerPermission
ROLE_MARKETING_LINKS_READ: ProtoManagerPermission
ROLE_MARKETING_LINKS_EDIT: ProtoManagerPermission
ROLE_USER_EXPORT: ProtoManagerPermission
ROLE_USER_DELETE: ProtoManagerPermission
ROLE_REGIONS_ADMIN: ProtoManagerPermission
ROLE_COPY_ADMIN: ProtoManagerPermission
ROLE_LIVECHAT: ProtoManagerPermission
ROLE_CTID_NOTIFICATIONS: ProtoManagerPermission
ROLE_PROFILES_EDIT: ProtoManagerPermission
ROLE_MARKETING_SEND_PUSH: ProtoManagerPermission
ROLE_MARKETING_SEND_BLOTTER_MESSAGE: ProtoManagerPermission
ROLE_MANAGER_CHANGE_OWN_PASSWORD: ProtoManagerPermission
ROLE_WHITE_LABELS_SUPERVISOR: ProtoManagerPermission
ROLE_REPORT_FULL_EDIT: ProtoManagerPermission
ROLE_PROP_EDIT: ProtoManagerPermission
ROLE_PROP_READ: ProtoManagerPermission
ORDER_ACCEPTED: ProtoExecutionType
ORDER_FILLED: ProtoExecutionType
ORDER_REPLACED: ProtoExecutionType
ORDER_CANCELLED: ProtoExecutionType
ORDER_EXPIRED: ProtoExecutionType
ORDER_REJECTED: ProtoExecutionType
ORDER_CANCEL_REJECTED: ProtoExecutionType
SWAP: ProtoExecutionType
DEPOSIT_WITHDRAW: ProtoExecutionType
ORDER_PARTIAL_FILL: ProtoExecutionType
BONUS_DEPOSIT_WITHDRAW: ProtoExecutionType
PROTO_FOREX: ProtoAssetType
PROTO_METALS: ProtoAssetType
PROTO_INDICES: ProtoAssetType
PROTO_COMMODITY: ProtoAssetType
PROTO_STOCK: ProtoAssetType
PROTO_CRYPTO: ProtoAssetType
PROTO_OTHER: ProtoAssetType
FILLED: ProtoDealStatus
PARTIALLY_FILLED: ProtoDealStatus
REJECTED: ProtoDealStatus
INTERNALLY_REJECTED: ProtoDealStatus
ERROR: ProtoDealStatus
MISSED: ProtoDealStatus
MARKET_DEAL: ProtoDealType
LIMIT_DEAL: ProtoDealType
BID: ProtoQuoteType
ASK: ProtoQuoteType
MANUAL_DEAL_REASON_ALWAYS_MANUAL: ProtoManualDealReason
MANUAL_DEAL_REASON_VOLUME: ProtoManualDealReason
MANUAL_DEAL_REASON_MAX_GAP_TOLERANCE: ProtoManualDealReason
MANUAL_DEAL_REASON_EMPTY_DOM: ProtoManualDealReason
NEW: ProtoRequestStatus
APPROVED: ProtoRequestStatus
DECLINED: ProtoRequestStatus
CANCELLED: ProtoRequestStatus
ACCORDING_TO_LEVERAGE: ProtoLimitedRiskMarginCalculationStrategy
ACCORDING_TO_GSL: ProtoLimitedRiskMarginCalculationStrategy
ACCORDING_TO_GSL_AND_LEVERAGE: ProtoLimitedRiskMarginCalculationStrategy
REJECT_RESET: ProtoManualDealTimeoutAction
EXECUTE: ProtoManualDealTimeoutAction
MANAGER: ProtoBonusOwner
IB: ProtoBonusOwner
BOOKA: ProtoExecutionPolicy
BOOKB: ProtoExecutionPolicy
BOOKA_WITH_CONDITION: ProtoExecutionPolicy
M1: ProtoTrendbarPeriod
M2: ProtoTrendbarPeriod
M3: ProtoTrendbarPeriod
M4: ProtoTrendbarPeriod
M5: ProtoTrendbarPeriod
M10: ProtoTrendbarPeriod
M15: ProtoTrendbarPeriod
M30: ProtoTrendbarPeriod
H1: ProtoTrendbarPeriod
H4: ProtoTrendbarPeriod
H12: ProtoTrendbarPeriod
D1: ProtoTrendbarPeriod
W1: ProtoTrendbarPeriod
MN1: ProtoTrendbarPeriod
M_1: ProtoTimeframe
M_2: ProtoTimeframe
M_3: ProtoTimeframe
M_4: ProtoTimeframe
M_5: ProtoTimeframe
M_6: ProtoTimeframe
M_7: ProtoTimeframe
M_8: ProtoTimeframe
M_9: ProtoTimeframe
M_10: ProtoTimeframe
M_15: ProtoTimeframe
M_20: ProtoTimeframe
M_30: ProtoTimeframe
M_45: ProtoTimeframe
H_1: ProtoTimeframe
H_2: ProtoTimeframe
H_3: ProtoTimeframe
H_4: ProtoTimeframe
H_6: ProtoTimeframe
H_8: ProtoTimeframe
H_12: ProtoTimeframe
D_1: ProtoTimeframe
D_2: ProtoTimeframe
D_3: ProtoTimeframe
W_1: ProtoTimeframe
MN_1: ProtoTimeframe
REGULAR_OHLC: ProtoTrendbarType
HEIKIN_ASHI: ProtoTrendbarType

class ProtoTrendbar(_message.Message):
    __slots__ = ("volume", "period", "low", "deltaOpen", "deltaClose", "deltaHigh", "utcTimestampInMinutes", "utcLastUpdateTimestamp")
    VOLUME_FIELD_NUMBER: _ClassVar[int]
    PERIOD_FIELD_NUMBER: _ClassVar[int]
    LOW_FIELD_NUMBER: _ClassVar[int]
    DELTAOPEN_FIELD_NUMBER: _ClassVar[int]
    DELTACLOSE_FIELD_NUMBER: _ClassVar[int]
    DELTAHIGH_FIELD_NUMBER: _ClassVar[int]
    UTCTIMESTAMPINMINUTES_FIELD_NUMBER: _ClassVar[int]
    UTCLASTUPDATETIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    volume: int
    period: ProtoTrendbarPeriod
    low: int
    deltaOpen: int
    deltaClose: int
    deltaHigh: int
    utcTimestampInMinutes: int
    utcLastUpdateTimestamp: int
    def __init__(self, volume: _Optional[int] = ..., period: _Optional[_Union[ProtoTrendbarPeriod, str]] = ..., low: _Optional[int] = ..., deltaOpen: _Optional[int] = ..., deltaClose: _Optional[int] = ..., deltaHigh: _Optional[int] = ..., utcTimestampInMinutes: _Optional[int] = ..., utcLastUpdateTimestamp: _Optional[int] = ...) -> None: ...

class ProtoTradeData(_message.Message):
    __slots__ = ("symbolId", "volume", "tradeSide", "traderId", "openTimestamp", "closeTimestamp", "label", "comment", "channel", "measurementUnits", "lotSize", "spreadBetting", "stake", "desiredVWAP", "guaranteedStopLoss")
    SYMBOLID_FIELD_NUMBER: _ClassVar[int]
    VOLUME_FIELD_NUMBER: _ClassVar[int]
    TRADESIDE_FIELD_NUMBER: _ClassVar[int]
    TRADERID_FIELD_NUMBER: _ClassVar[int]
    OPENTIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    CLOSETIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    LABEL_FIELD_NUMBER: _ClassVar[int]
    COMMENT_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_FIELD_NUMBER: _ClassVar[int]
    MEASUREMENTUNITS_FIELD_NUMBER: _ClassVar[int]
    LOTSIZE_FIELD_NUMBER: _ClassVar[int]
    SPREADBETTING_FIELD_NUMBER: _ClassVar[int]
    STAKE_FIELD_NUMBER: _ClassVar[int]
    DESIREDVWAP_FIELD_NUMBER: _ClassVar[int]
    GUARANTEEDSTOPLOSS_FIELD_NUMBER: _ClassVar[int]
    symbolId: int
    volume: int
    tradeSide: ProtoTradeSide
    traderId: int
    openTimestamp: int
    closeTimestamp: int
    label: str
    comment: str
    channel: str
    measurementUnits: str
    lotSize: int
    spreadBetting: bool
    stake: int
    desiredVWAP: float
    guaranteedStopLoss: bool
    def __init__(self, symbolId: _Optional[int] = ..., volume: _Optional[int] = ..., tradeSide: _Optional[_Union[ProtoTradeSide, str]] = ..., traderId: _Optional[int] = ..., openTimestamp: _Optional[int] = ..., closeTimestamp: _Optional[int] = ..., label: _Optional[str] = ..., comment: _Optional[str] = ..., channel: _Optional[str] = ..., measurementUnits: _Optional[str] = ..., lotSize: _Optional[int] = ..., spreadBetting: bool = ..., stake: _Optional[int] = ..., desiredVWAP: _Optional[float] = ..., guaranteedStopLoss: bool = ...) -> None: ...

class ProtoPosition(_message.Message):
    __slots__ = ("positionId", "tradeData", "positionStatus", "swap", "price", "stopLoss", "takeProfit", "utcLastUpdateTimestamp", "bookType", "commission", "marginRate", "introducingBrokerCommission", "pocketCommission", "pocketMarkup", "mirroringCommission", "guaranteedStopLoss", "usedMargin", "trailingStopLoss", "stopLossTriggerMethod", "moneyDigits", "pnlConversionFeeRate")
    POSITIONID_FIELD_NUMBER: _ClassVar[int]
    TRADEDATA_FIELD_NUMBER: _ClassVar[int]
    POSITIONSTATUS_FIELD_NUMBER: _ClassVar[int]
    SWAP_FIELD_NUMBER: _ClassVar[int]
    PRICE_FIELD_NUMBER: _ClassVar[int]
    STOPLOSS_FIELD_NUMBER: _ClassVar[int]
    TAKEPROFIT_FIELD_NUMBER: _ClassVar[int]
    UTCLASTUPDATETIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    BOOKTYPE_FIELD_NUMBER: _ClassVar[int]
    COMMISSION_FIELD_NUMBER: _ClassVar[int]
    MARGINRATE_FIELD_NUMBER: _ClassVar[int]
    INTRODUCINGBROKERCOMMISSION_FIELD_NUMBER: _ClassVar[int]
    POCKETCOMMISSION_FIELD_NUMBER: _ClassVar[int]
    POCKETMARKUP_FIELD_NUMBER: _ClassVar[int]
    MIRRORINGCOMMISSION_FIELD_NUMBER: _ClassVar[int]
    GUARANTEEDSTOPLOSS_FIELD_NUMBER: _ClassVar[int]
    USEDMARGIN_FIELD_NUMBER: _ClassVar[int]
    TRAILINGSTOPLOSS_FIELD_NUMBER: _ClassVar[int]
    STOPLOSSTRIGGERMETHOD_FIELD_NUMBER: _ClassVar[int]
    MONEYDIGITS_FIELD_NUMBER: _ClassVar[int]
    PNLCONVERSIONFEERATE_FIELD_NUMBER: _ClassVar[int]
    positionId: int
    tradeData: ProtoTradeData
    positionStatus: ProtoPositionStatus
    swap: int
    price: float
    stopLoss: float
    takeProfit: float
    utcLastUpdateTimestamp: int
    bookType: ProtoBookType
    commission: int
    marginRate: float
    introducingBrokerCommission: int
    pocketCommission: int
    pocketMarkup: int
    mirroringCommission: int
    guaranteedStopLoss: bool
    usedMargin: int
    trailingStopLoss: bool
    stopLossTriggerMethod: ProtoOrderTriggerMethod
    moneyDigits: int
    pnlConversionFeeRate: int
    def __init__(self, positionId: _Optional[int] = ..., tradeData: _Optional[_Union[ProtoTradeData, _Mapping]] = ..., positionStatus: _Optional[_Union[ProtoPositionStatus, str]] = ..., swap: _Optional[int] = ..., price: _Optional[float] = ..., stopLoss: _Optional[float] = ..., takeProfit: _Optional[float] = ..., utcLastUpdateTimestamp: _Optional[int] = ..., bookType: _Optional[_Union[ProtoBookType, str]] = ..., commission: _Optional[int] = ..., marginRate: _Optional[float] = ..., introducingBrokerCommission: _Optional[int] = ..., pocketCommission: _Optional[int] = ..., pocketMarkup: _Optional[int] = ..., mirroringCommission: _Optional[int] = ..., guaranteedStopLoss: bool = ..., usedMargin: _Optional[int] = ..., trailingStopLoss: bool = ..., stopLossTriggerMethod: _Optional[_Union[ProtoOrderTriggerMethod, str]] = ..., moneyDigits: _Optional[int] = ..., pnlConversionFeeRate: _Optional[int] = ...) -> None: ...

class ProtoOrder(_message.Message):
    __slots__ = ("orderId", "tradeData", "orderType", "orderStatus", "expirationTimestamp", "executionPrice", "executedVolume", "stopLoss", "takeProfit", "utcLastUpdateTimestamp", "bookType", "method", "baseSlippagePrice", "closingOrder", "limitPrice", "stopPrice", "clientOrderId", "commission", "timeInForce", "positionId", "relativeStopLoss", "relativeTakeProfit", "introducingBrokerCommission", "pocketCommission", "pocketMarkup", "mirroringCommission", "originalClientOrderId", "checkTolerance", "login", "name", "lastName", "isStopOut", "trailingStopLoss", "closeWithPID", "stopTriggerMethod", "stopLossTriggerMethod", "slippageInPoints", "desiredOpenTimestamp", "ocoOrderId", "moneyDigits")
    ORDERID_FIELD_NUMBER: _ClassVar[int]
    TRADEDATA_FIELD_NUMBER: _ClassVar[int]
    ORDERTYPE_FIELD_NUMBER: _ClassVar[int]
    ORDERSTATUS_FIELD_NUMBER: _ClassVar[int]
    EXPIRATIONTIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    EXECUTIONPRICE_FIELD_NUMBER: _ClassVar[int]
    EXECUTEDVOLUME_FIELD_NUMBER: _ClassVar[int]
    STOPLOSS_FIELD_NUMBER: _ClassVar[int]
    TAKEPROFIT_FIELD_NUMBER: _ClassVar[int]
    UTCLASTUPDATETIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    BOOKTYPE_FIELD_NUMBER: _ClassVar[int]
    METHOD_FIELD_NUMBER: _ClassVar[int]
    BASESLIPPAGEPRICE_FIELD_NUMBER: _ClassVar[int]
    CLOSINGORDER_FIELD_NUMBER: _ClassVar[int]
    LIMITPRICE_FIELD_NUMBER: _ClassVar[int]
    STOPPRICE_FIELD_NUMBER: _ClassVar[int]
    CLIENTORDERID_FIELD_NUMBER: _ClassVar[int]
    COMMISSION_FIELD_NUMBER: _ClassVar[int]
    TIMEINFORCE_FIELD_NUMBER: _ClassVar[int]
    POSITIONID_FIELD_NUMBER: _ClassVar[int]
    RELATIVESTOPLOSS_FIELD_NUMBER: _ClassVar[int]
    RELATIVETAKEPROFIT_FIELD_NUMBER: _ClassVar[int]
    INTRODUCINGBROKERCOMMISSION_FIELD_NUMBER: _ClassVar[int]
    POCKETCOMMISSION_FIELD_NUMBER: _ClassVar[int]
    POCKETMARKUP_FIELD_NUMBER: _ClassVar[int]
    MIRRORINGCOMMISSION_FIELD_NUMBER: _ClassVar[int]
    ORIGINALCLIENTORDERID_FIELD_NUMBER: _ClassVar[int]
    CHECKTOLERANCE_FIELD_NUMBER: _ClassVar[int]
    LOGIN_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    LASTNAME_FIELD_NUMBER: _ClassVar[int]
    ISSTOPOUT_FIELD_NUMBER: _ClassVar[int]
    TRAILINGSTOPLOSS_FIELD_NUMBER: _ClassVar[int]
    CLOSEWITHPID_FIELD_NUMBER: _ClassVar[int]
    STOPTRIGGERMETHOD_FIELD_NUMBER: _ClassVar[int]
    STOPLOSSTRIGGERMETHOD_FIELD_NUMBER: _ClassVar[int]
    SLIPPAGEINPOINTS_FIELD_NUMBER: _ClassVar[int]
    DESIREDOPENTIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    OCOORDERID_FIELD_NUMBER: _ClassVar[int]
    MONEYDIGITS_FIELD_NUMBER: _ClassVar[int]
    orderId: int
    tradeData: ProtoTradeData
    orderType: ProtoOrderType
    orderStatus: ProtoOrderStatus
    expirationTimestamp: int
    executionPrice: float
    executedVolume: int
    stopLoss: float
    takeProfit: float
    utcLastUpdateTimestamp: int
    bookType: ProtoBookType
    method: str
    baseSlippagePrice: float
    closingOrder: bool
    limitPrice: float
    stopPrice: float
    clientOrderId: str
    commission: int
    timeInForce: ProtoTimeInForce
    positionId: int
    relativeStopLoss: int
    relativeTakeProfit: int
    introducingBrokerCommission: int
    pocketCommission: int
    pocketMarkup: int
    mirroringCommission: int
    originalClientOrderId: str
    checkTolerance: bool
    login: int
    name: str
    lastName: str
    isStopOut: bool
    trailingStopLoss: bool
    closeWithPID: int
    stopTriggerMethod: ProtoOrderTriggerMethod
    stopLossTriggerMethod: ProtoOrderTriggerMethod
    slippageInPoints: int
    desiredOpenTimestamp: int
    ocoOrderId: int
    moneyDigits: int
    def __init__(self, orderId: _Optional[int] = ..., tradeData: _Optional[_Union[ProtoTradeData, _Mapping]] = ..., orderType: _Optional[_Union[ProtoOrderType, str]] = ..., orderStatus: _Optional[_Union[ProtoOrderStatus, str]] = ..., expirationTimestamp: _Optional[int] = ..., executionPrice: _Optional[float] = ..., executedVolume: _Optional[int] = ..., stopLoss: _Optional[float] = ..., takeProfit: _Optional[float] = ..., utcLastUpdateTimestamp: _Optional[int] = ..., bookType: _Optional[_Union[ProtoBookType, str]] = ..., method: _Optional[str] = ..., baseSlippagePrice: _Optional[float] = ..., closingOrder: bool = ..., limitPrice: _Optional[float] = ..., stopPrice: _Optional[float] = ..., clientOrderId: _Optional[str] = ..., commission: _Optional[int] = ..., timeInForce: _Optional[_Union[ProtoTimeInForce, str]] = ..., positionId: _Optional[int] = ..., relativeStopLoss: _Optional[int] = ..., relativeTakeProfit: _Optional[int] = ..., introducingBrokerCommission: _Optional[int] = ..., pocketCommission: _Optional[int] = ..., pocketMarkup: _Optional[int] = ..., mirroringCommission: _Optional[int] = ..., originalClientOrderId: _Optional[str] = ..., checkTolerance: bool = ..., login: _Optional[int] = ..., name: _Optional[str] = ..., lastName: _Optional[str] = ..., isStopOut: bool = ..., trailingStopLoss: bool = ..., closeWithPID: _Optional[int] = ..., stopTriggerMethod: _Optional[_Union[ProtoOrderTriggerMethod, str]] = ..., stopLossTriggerMethod: _Optional[_Union[ProtoOrderTriggerMethod, str]] = ..., slippageInPoints: _Optional[int] = ..., desiredOpenTimestamp: _Optional[int] = ..., ocoOrderId: _Optional[int] = ..., moneyDigits: _Optional[int] = ...) -> None: ...

class ProtoClosePositionDetail(_message.Message):
    __slots__ = ("entryPrice", "profit", "swap", "commission", "balance", "comment", "stopLoss", "takeProfit", "quoteToDepositConversionRate", "closedVolume", "balanceVersion", "introducingBrokerCommission", "pocketCommission", "pocketMarkup", "equity", "netProfit", "mirroringCommission", "depositToIbDepositRate", "minEquity", "maxEquity", "rebate", "balanceHistoryId", "markup", "equityBasedRoi", "closedStake", "ibCommissionsPaid", "nonWithdrawableBonus", "stopLossTriggerMethod", "offsetDealTimestamp", "moneyDigits", "pnlConversionFee")
    ENTRYPRICE_FIELD_NUMBER: _ClassVar[int]
    PROFIT_FIELD_NUMBER: _ClassVar[int]
    SWAP_FIELD_NUMBER: _ClassVar[int]
    COMMISSION_FIELD_NUMBER: _ClassVar[int]
    BALANCE_FIELD_NUMBER: _ClassVar[int]
    COMMENT_FIELD_NUMBER: _ClassVar[int]
    STOPLOSS_FIELD_NUMBER: _ClassVar[int]
    TAKEPROFIT_FIELD_NUMBER: _ClassVar[int]
    QUOTETODEPOSITCONVERSIONRATE_FIELD_NUMBER: _ClassVar[int]
    CLOSEDVOLUME_FIELD_NUMBER: _ClassVar[int]
    BALANCEVERSION_FIELD_NUMBER: _ClassVar[int]
    INTRODUCINGBROKERCOMMISSION_FIELD_NUMBER: _ClassVar[int]
    POCKETCOMMISSION_FIELD_NUMBER: _ClassVar[int]
    POCKETMARKUP_FIELD_NUMBER: _ClassVar[int]
    EQUITY_FIELD_NUMBER: _ClassVar[int]
    NETPROFIT_FIELD_NUMBER: _ClassVar[int]
    MIRRORINGCOMMISSION_FIELD_NUMBER: _ClassVar[int]
    DEPOSITTOIBDEPOSITRATE_FIELD_NUMBER: _ClassVar[int]
    MINEQUITY_FIELD_NUMBER: _ClassVar[int]
    MAXEQUITY_FIELD_NUMBER: _ClassVar[int]
    REBATE_FIELD_NUMBER: _ClassVar[int]
    BALANCEHISTORYID_FIELD_NUMBER: _ClassVar[int]
    MARKUP_FIELD_NUMBER: _ClassVar[int]
    EQUITYBASEDROI_FIELD_NUMBER: _ClassVar[int]
    CLOSEDSTAKE_FIELD_NUMBER: _ClassVar[int]
    IBCOMMISSIONSPAID_FIELD_NUMBER: _ClassVar[int]
    NONWITHDRAWABLEBONUS_FIELD_NUMBER: _ClassVar[int]
    STOPLOSSTRIGGERMETHOD_FIELD_NUMBER: _ClassVar[int]
    OFFSETDEALTIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    MONEYDIGITS_FIELD_NUMBER: _ClassVar[int]
    PNLCONVERSIONFEE_FIELD_NUMBER: _ClassVar[int]
    entryPrice: float
    profit: int
    swap: int
    commission: int
    balance: int
    comment: str
    stopLoss: float
    takeProfit: float
    quoteToDepositConversionRate: float
    closedVolume: int
    balanceVersion: int
    introducingBrokerCommission: int
    pocketCommission: int
    pocketMarkup: int
    equity: int
    netProfit: int
    mirroringCommission: int
    depositToIbDepositRate: float
    minEquity: int
    maxEquity: int
    rebate: int
    balanceHistoryId: int
    markup: int
    equityBasedRoi: float
    closedStake: int
    ibCommissionsPaid: bool
    nonWithdrawableBonus: int
    stopLossTriggerMethod: ProtoOrderTriggerMethod
    offsetDealTimestamp: int
    moneyDigits: int
    pnlConversionFee: int
    def __init__(self, entryPrice: _Optional[float] = ..., profit: _Optional[int] = ..., swap: _Optional[int] = ..., commission: _Optional[int] = ..., balance: _Optional[int] = ..., comment: _Optional[str] = ..., stopLoss: _Optional[float] = ..., takeProfit: _Optional[float] = ..., quoteToDepositConversionRate: _Optional[float] = ..., closedVolume: _Optional[int] = ..., balanceVersion: _Optional[int] = ..., introducingBrokerCommission: _Optional[int] = ..., pocketCommission: _Optional[int] = ..., pocketMarkup: _Optional[int] = ..., equity: _Optional[int] = ..., netProfit: _Optional[int] = ..., mirroringCommission: _Optional[int] = ..., depositToIbDepositRate: _Optional[float] = ..., minEquity: _Optional[int] = ..., maxEquity: _Optional[int] = ..., rebate: _Optional[int] = ..., balanceHistoryId: _Optional[int] = ..., markup: _Optional[int] = ..., equityBasedRoi: _Optional[float] = ..., closedStake: _Optional[int] = ..., ibCommissionsPaid: bool = ..., nonWithdrawableBonus: _Optional[int] = ..., stopLossTriggerMethod: _Optional[_Union[ProtoOrderTriggerMethod, str]] = ..., offsetDealTimestamp: _Optional[int] = ..., moneyDigits: _Optional[int] = ..., pnlConversionFee: _Optional[int] = ...) -> None: ...

class ProtoOrderAction(_message.Message):
    __slots__ = ("actionId", "actionType", "actionStatus", "expirationTimestamp", "volume", "price", "stopLoss", "takeProfit", "sessionId", "clientRequestId", "label", "comment", "channel", "executeTimestamp", "relativeStopLoss", "relativeTakeProfit", "stopTriggerMethod", "stopLossTriggerMethod", "desiredOpenTimestamp", "ocoOrderId")
    ACTIONID_FIELD_NUMBER: _ClassVar[int]
    ACTIONTYPE_FIELD_NUMBER: _ClassVar[int]
    ACTIONSTATUS_FIELD_NUMBER: _ClassVar[int]
    EXPIRATIONTIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    VOLUME_FIELD_NUMBER: _ClassVar[int]
    PRICE_FIELD_NUMBER: _ClassVar[int]
    STOPLOSS_FIELD_NUMBER: _ClassVar[int]
    TAKEPROFIT_FIELD_NUMBER: _ClassVar[int]
    SESSIONID_FIELD_NUMBER: _ClassVar[int]
    CLIENTREQUESTID_FIELD_NUMBER: _ClassVar[int]
    LABEL_FIELD_NUMBER: _ClassVar[int]
    COMMENT_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_FIELD_NUMBER: _ClassVar[int]
    EXECUTETIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    RELATIVESTOPLOSS_FIELD_NUMBER: _ClassVar[int]
    RELATIVETAKEPROFIT_FIELD_NUMBER: _ClassVar[int]
    STOPTRIGGERMETHOD_FIELD_NUMBER: _ClassVar[int]
    STOPLOSSTRIGGERMETHOD_FIELD_NUMBER: _ClassVar[int]
    DESIREDOPENTIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    OCOORDERID_FIELD_NUMBER: _ClassVar[int]
    actionId: int
    actionType: ProtoActionType
    actionStatus: ProtoActionStatus
    expirationTimestamp: int
    volume: int
    price: int
    stopLoss: int
    takeProfit: int
    sessionId: str
    clientRequestId: str
    label: str
    comment: str
    channel: str
    executeTimestamp: int
    relativeStopLoss: int
    relativeTakeProfit: int
    stopTriggerMethod: ProtoOrderTriggerMethod
    stopLossTriggerMethod: ProtoOrderTriggerMethod
    desiredOpenTimestamp: int
    ocoOrderId: int
    def __init__(self, actionId: _Optional[int] = ..., actionType: _Optional[_Union[ProtoActionType, str]] = ..., actionStatus: _Optional[_Union[ProtoActionStatus, str]] = ..., expirationTimestamp: _Optional[int] = ..., volume: _Optional[int] = ..., price: _Optional[int] = ..., stopLoss: _Optional[int] = ..., takeProfit: _Optional[int] = ..., sessionId: _Optional[str] = ..., clientRequestId: _Optional[str] = ..., label: _Optional[str] = ..., comment: _Optional[str] = ..., channel: _Optional[str] = ..., executeTimestamp: _Optional[int] = ..., relativeStopLoss: _Optional[int] = ..., relativeTakeProfit: _Optional[int] = ..., stopTriggerMethod: _Optional[_Union[ProtoOrderTriggerMethod, str]] = ..., stopLossTriggerMethod: _Optional[_Union[ProtoOrderTriggerMethod, str]] = ..., desiredOpenTimestamp: _Optional[int] = ..., ocoOrderId: _Optional[int] = ...) -> None: ...

class ProtoDepositWithdraw(_message.Message):
    __slots__ = ("operationType", "balanceHistoryId", "traderId", "balance", "delta", "changeBalanceTimestamp", "comment", "externalNote", "balanceVersion", "equity", "minEquity", "maxEquity", "nonWithdrawableBonus", "source", "externalId", "moneyDigits")
    OPERATIONTYPE_FIELD_NUMBER: _ClassVar[int]
    BALANCEHISTORYID_FIELD_NUMBER: _ClassVar[int]
    TRADERID_FIELD_NUMBER: _ClassVar[int]
    BALANCE_FIELD_NUMBER: _ClassVar[int]
    DELTA_FIELD_NUMBER: _ClassVar[int]
    CHANGEBALANCETIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    COMMENT_FIELD_NUMBER: _ClassVar[int]
    EXTERNALNOTE_FIELD_NUMBER: _ClassVar[int]
    BALANCEVERSION_FIELD_NUMBER: _ClassVar[int]
    EQUITY_FIELD_NUMBER: _ClassVar[int]
    MINEQUITY_FIELD_NUMBER: _ClassVar[int]
    MAXEQUITY_FIELD_NUMBER: _ClassVar[int]
    NONWITHDRAWABLEBONUS_FIELD_NUMBER: _ClassVar[int]
    SOURCE_FIELD_NUMBER: _ClassVar[int]
    EXTERNALID_FIELD_NUMBER: _ClassVar[int]
    MONEYDIGITS_FIELD_NUMBER: _ClassVar[int]
    operationType: ProtoChangeBalanceType
    balanceHistoryId: int
    traderId: int
    balance: int
    delta: int
    changeBalanceTimestamp: int
    comment: str
    externalNote: str
    balanceVersion: int
    equity: int
    minEquity: int
    maxEquity: int
    nonWithdrawableBonus: int
    source: str
    externalId: str
    moneyDigits: int
    def __init__(self, operationType: _Optional[_Union[ProtoChangeBalanceType, str]] = ..., balanceHistoryId: _Optional[int] = ..., traderId: _Optional[int] = ..., balance: _Optional[int] = ..., delta: _Optional[int] = ..., changeBalanceTimestamp: _Optional[int] = ..., comment: _Optional[str] = ..., externalNote: _Optional[str] = ..., balanceVersion: _Optional[int] = ..., equity: _Optional[int] = ..., minEquity: _Optional[int] = ..., maxEquity: _Optional[int] = ..., nonWithdrawableBonus: _Optional[int] = ..., source: _Optional[str] = ..., externalId: _Optional[str] = ..., moneyDigits: _Optional[int] = ...) -> None: ...

class ProtoBonusDepositWithdraw(_message.Message):
    __slots__ = ("operationType", "bonusHistoryId", "traderId", "managerBonus", "managerDelta", "ibBonus", "ibDelta", "changeBonusTimestamp", "comment", "externalNote", "introducingBrokerId", "moneyDigits")
    OPERATIONTYPE_FIELD_NUMBER: _ClassVar[int]
    BONUSHISTORYID_FIELD_NUMBER: _ClassVar[int]
    TRADERID_FIELD_NUMBER: _ClassVar[int]
    MANAGERBONUS_FIELD_NUMBER: _ClassVar[int]
    MANAGERDELTA_FIELD_NUMBER: _ClassVar[int]
    IBBONUS_FIELD_NUMBER: _ClassVar[int]
    IBDELTA_FIELD_NUMBER: _ClassVar[int]
    CHANGEBONUSTIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    COMMENT_FIELD_NUMBER: _ClassVar[int]
    EXTERNALNOTE_FIELD_NUMBER: _ClassVar[int]
    INTRODUCINGBROKERID_FIELD_NUMBER: _ClassVar[int]
    MONEYDIGITS_FIELD_NUMBER: _ClassVar[int]
    operationType: ProtoChangeBonusType
    bonusHistoryId: int
    traderId: int
    managerBonus: int
    managerDelta: int
    ibBonus: int
    ibDelta: int
    changeBonusTimestamp: int
    comment: str
    externalNote: str
    introducingBrokerId: int
    moneyDigits: int
    def __init__(self, operationType: _Optional[_Union[ProtoChangeBonusType, str]] = ..., bonusHistoryId: _Optional[int] = ..., traderId: _Optional[int] = ..., managerBonus: _Optional[int] = ..., managerDelta: _Optional[int] = ..., ibBonus: _Optional[int] = ..., ibDelta: _Optional[int] = ..., changeBonusTimestamp: _Optional[int] = ..., comment: _Optional[str] = ..., externalNote: _Optional[str] = ..., introducingBrokerId: _Optional[int] = ..., moneyDigits: _Optional[int] = ...) -> None: ...

class ProtoTrader(_message.Message):
    __slots__ = ("traderId", "login", "groupId", "balance", "accountType", "name", "passwordHash", "description", "status", "countryId", "state", "city", "address", "zipCode", "phone", "phonePassword", "email", "documentId", "registrationTimestamp", "lastConnectTimestamp", "online", "utcLastUpdateTimestamp", "deleted", "balanceVersion", "introducingBroker", "parentIntroducingBrokerIdIsNull", "parentIntroducingBrokerId", "introducingBrokerCommissionRate", "pocketCommissionRate", "pocketMarkupRate", "defaultIntroducingBrokerCommissionRate", "defaultPocketCommissionRate", "defaultPocketMarkupRate", "defaultRebateRate", "defaultIbCommissionsType", "ibCommissionsType", "managerBonus", "ibBonus", "showPersonalData", "splitRevenue", "rankIdIsNull", "rankId", "hasRank", "rank", "lastName", "defaultSplitRevenue", "accessRights", "sendOwnStatement", "depositAssetId", "swapFree", "nonWithdrawableBonus", "leverageInCents", "moveToIBGroup", "totalMarginCalculationType", "brokerName", "maxLeverage", "freeTrades", "version", "subAccountOf", "maxNOP", "disablePasswordLogin", "isLimitedRisk", "limitedRiskMarginCalculationStrategy", "moneyDigits", "managementFee", "sendStatementToBroker", "defaultIbCommissionSymbolCategory", "ibCommissionSymbolCategory", "fairStopOut")
    TRADERID_FIELD_NUMBER: _ClassVar[int]
    LOGIN_FIELD_NUMBER: _ClassVar[int]
    GROUPID_FIELD_NUMBER: _ClassVar[int]
    BALANCE_FIELD_NUMBER: _ClassVar[int]
    ACCOUNTTYPE_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    PASSWORDHASH_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    COUNTRYID_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    CITY_FIELD_NUMBER: _ClassVar[int]
    ADDRESS_FIELD_NUMBER: _ClassVar[int]
    ZIPCODE_FIELD_NUMBER: _ClassVar[int]
    PHONE_FIELD_NUMBER: _ClassVar[int]
    PHONEPASSWORD_FIELD_NUMBER: _ClassVar[int]
    EMAIL_FIELD_NUMBER: _ClassVar[int]
    DOCUMENTID_FIELD_NUMBER: _ClassVar[int]
    REGISTRATIONTIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    LASTCONNECTTIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    ONLINE_FIELD_NUMBER: _ClassVar[int]
    UTCLASTUPDATETIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    DELETED_FIELD_NUMBER: _ClassVar[int]
    BALANCEVERSION_FIELD_NUMBER: _ClassVar[int]
    INTRODUCINGBROKER_FIELD_NUMBER: _ClassVar[int]
    PARENTINTRODUCINGBROKERIDISNULL_FIELD_NUMBER: _ClassVar[int]
    PARENTINTRODUCINGBROKERID_FIELD_NUMBER: _ClassVar[int]
    INTRODUCINGBROKERCOMMISSIONRATE_FIELD_NUMBER: _ClassVar[int]
    POCKETCOMMISSIONRATE_FIELD_NUMBER: _ClassVar[int]
    POCKETMARKUPRATE_FIELD_NUMBER: _ClassVar[int]
    DEFAULTINTRODUCINGBROKERCOMMISSIONRATE_FIELD_NUMBER: _ClassVar[int]
    DEFAULTPOCKETCOMMISSIONRATE_FIELD_NUMBER: _ClassVar[int]
    DEFAULTPOCKETMARKUPRATE_FIELD_NUMBER: _ClassVar[int]
    DEFAULTREBATERATE_FIELD_NUMBER: _ClassVar[int]
    DEFAULTIBCOMMISSIONSTYPE_FIELD_NUMBER: _ClassVar[int]
    IBCOMMISSIONSTYPE_FIELD_NUMBER: _ClassVar[int]
    MANAGERBONUS_FIELD_NUMBER: _ClassVar[int]
    IBBONUS_FIELD_NUMBER: _ClassVar[int]
    SHOWPERSONALDATA_FIELD_NUMBER: _ClassVar[int]
    SPLITREVENUE_FIELD_NUMBER: _ClassVar[int]
    RANKIDISNULL_FIELD_NUMBER: _ClassVar[int]
    RANKID_FIELD_NUMBER: _ClassVar[int]
    HASRANK_FIELD_NUMBER: _ClassVar[int]
    RANK_FIELD_NUMBER: _ClassVar[int]
    LASTNAME_FIELD_NUMBER: _ClassVar[int]
    DEFAULTSPLITREVENUE_FIELD_NUMBER: _ClassVar[int]
    ACCESSRIGHTS_FIELD_NUMBER: _ClassVar[int]
    SENDOWNSTATEMENT_FIELD_NUMBER: _ClassVar[int]
    DEPOSITASSETID_FIELD_NUMBER: _ClassVar[int]
    SWAPFREE_FIELD_NUMBER: _ClassVar[int]
    NONWITHDRAWABLEBONUS_FIELD_NUMBER: _ClassVar[int]
    LEVERAGEINCENTS_FIELD_NUMBER: _ClassVar[int]
    MOVETOIBGROUP_FIELD_NUMBER: _ClassVar[int]
    TOTALMARGINCALCULATIONTYPE_FIELD_NUMBER: _ClassVar[int]
    BROKERNAME_FIELD_NUMBER: _ClassVar[int]
    MAXLEVERAGE_FIELD_NUMBER: _ClassVar[int]
    FREETRADES_FIELD_NUMBER: _ClassVar[int]
    VERSION_FIELD_NUMBER: _ClassVar[int]
    SUBACCOUNTOF_FIELD_NUMBER: _ClassVar[int]
    MAXNOP_FIELD_NUMBER: _ClassVar[int]
    DISABLEPASSWORDLOGIN_FIELD_NUMBER: _ClassVar[int]
    ISLIMITEDRISK_FIELD_NUMBER: _ClassVar[int]
    LIMITEDRISKMARGINCALCULATIONSTRATEGY_FIELD_NUMBER: _ClassVar[int]
    MONEYDIGITS_FIELD_NUMBER: _ClassVar[int]
    MANAGEMENTFEE_FIELD_NUMBER: _ClassVar[int]
    SENDSTATEMENTTOBROKER_FIELD_NUMBER: _ClassVar[int]
    DEFAULTIBCOMMISSIONSYMBOLCATEGORY_FIELD_NUMBER: _ClassVar[int]
    IBCOMMISSIONSYMBOLCATEGORY_FIELD_NUMBER: _ClassVar[int]
    FAIRSTOPOUT_FIELD_NUMBER: _ClassVar[int]
    traderId: int
    login: int
    groupId: int
    balance: int
    accountType: ProtoAccountType
    name: str
    passwordHash: str
    description: str
    status: str
    countryId: int
    state: str
    city: str
    address: str
    zipCode: str
    phone: str
    phonePassword: str
    email: str
    documentId: str
    registrationTimestamp: int
    lastConnectTimestamp: int
    online: bool
    utcLastUpdateTimestamp: int
    deleted: bool
    balanceVersion: int
    introducingBroker: bool
    parentIntroducingBrokerIdIsNull: bool
    parentIntroducingBrokerId: int
    introducingBrokerCommissionRate: int
    pocketCommissionRate: int
    pocketMarkupRate: int
    defaultIntroducingBrokerCommissionRate: int
    defaultPocketCommissionRate: int
    defaultPocketMarkupRate: int
    defaultRebateRate: int
    defaultIbCommissionsType: ProtoCommissionType
    ibCommissionsType: ProtoCommissionType
    managerBonus: int
    ibBonus: int
    showPersonalData: bool
    splitRevenue: bool
    rankIdIsNull: bool
    rankId: int
    hasRank: bool
    rank: _containers.RepeatedCompositeFieldContainer[ProtoTraderRank]
    lastName: str
    defaultSplitRevenue: bool
    accessRights: ProtoAccessRights
    sendOwnStatement: bool
    depositAssetId: int
    swapFree: bool
    nonWithdrawableBonus: int
    leverageInCents: int
    moveToIBGroup: bool
    totalMarginCalculationType: ProtoTotalMarginCalculationType
    brokerName: str
    maxLeverage: int
    freeTrades: bool
    version: int
    subAccountOf: int
    maxNOP: int
    disablePasswordLogin: bool
    isLimitedRisk: bool
    limitedRiskMarginCalculationStrategy: ProtoLimitedRiskMarginCalculationStrategy
    moneyDigits: int
    managementFee: int
    sendStatementToBroker: bool
    defaultIbCommissionSymbolCategory: _containers.RepeatedCompositeFieldContainer[ProtoIbCommissionSymbolCategory]
    ibCommissionSymbolCategory: _containers.RepeatedCompositeFieldContainer[ProtoIbCommissionSymbolCategory]
    fairStopOut: bool
    def __init__(self, traderId: _Optional[int] = ..., login: _Optional[int] = ..., groupId: _Optional[int] = ..., balance: _Optional[int] = ..., accountType: _Optional[_Union[ProtoAccountType, str]] = ..., name: _Optional[str] = ..., passwordHash: _Optional[str] = ..., description: _Optional[str] = ..., status: _Optional[str] = ..., countryId: _Optional[int] = ..., state: _Optional[str] = ..., city: _Optional[str] = ..., address: _Optional[str] = ..., zipCode: _Optional[str] = ..., phone: _Optional[str] = ..., phonePassword: _Optional[str] = ..., email: _Optional[str] = ..., documentId: _Optional[str] = ..., registrationTimestamp: _Optional[int] = ..., lastConnectTimestamp: _Optional[int] = ..., online: bool = ..., utcLastUpdateTimestamp: _Optional[int] = ..., deleted: bool = ..., balanceVersion: _Optional[int] = ..., introducingBroker: bool = ..., parentIntroducingBrokerIdIsNull: bool = ..., parentIntroducingBrokerId: _Optional[int] = ..., introducingBrokerCommissionRate: _Optional[int] = ..., pocketCommissionRate: _Optional[int] = ..., pocketMarkupRate: _Optional[int] = ..., defaultIntroducingBrokerCommissionRate: _Optional[int] = ..., defaultPocketCommissionRate: _Optional[int] = ..., defaultPocketMarkupRate: _Optional[int] = ..., defaultRebateRate: _Optional[int] = ..., defaultIbCommissionsType: _Optional[_Union[ProtoCommissionType, str]] = ..., ibCommissionsType: _Optional[_Union[ProtoCommissionType, str]] = ..., managerBonus: _Optional[int] = ..., ibBonus: _Optional[int] = ..., showPersonalData: bool = ..., splitRevenue: bool = ..., rankIdIsNull: bool = ..., rankId: _Optional[int] = ..., hasRank: bool = ..., rank: _Optional[_Iterable[_Union[ProtoTraderRank, _Mapping]]] = ..., lastName: _Optional[str] = ..., defaultSplitRevenue: bool = ..., accessRights: _Optional[_Union[ProtoAccessRights, str]] = ..., sendOwnStatement: bool = ..., depositAssetId: _Optional[int] = ..., swapFree: bool = ..., nonWithdrawableBonus: _Optional[int] = ..., leverageInCents: _Optional[int] = ..., moveToIBGroup: bool = ..., totalMarginCalculationType: _Optional[_Union[ProtoTotalMarginCalculationType, str]] = ..., brokerName: _Optional[str] = ..., maxLeverage: _Optional[int] = ..., freeTrades: bool = ..., version: _Optional[int] = ..., subAccountOf: _Optional[int] = ..., maxNOP: _Optional[int] = ..., disablePasswordLogin: bool = ..., isLimitedRisk: bool = ..., limitedRiskMarginCalculationStrategy: _Optional[_Union[ProtoLimitedRiskMarginCalculationStrategy, str]] = ..., moneyDigits: _Optional[int] = ..., managementFee: _Optional[int] = ..., sendStatementToBroker: bool = ..., defaultIbCommissionSymbolCategory: _Optional[_Iterable[_Union[ProtoIbCommissionSymbolCategory, _Mapping]]] = ..., ibCommissionSymbolCategory: _Optional[_Iterable[_Union[ProtoIbCommissionSymbolCategory, _Mapping]]] = ..., fairStopOut: bool = ...) -> None: ...

class ProtoTraderRank(_message.Message):
    __slots__ = ("id", "name", "volume", "parentIbPercentage", "brokerPercentage")
    ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    VOLUME_FIELD_NUMBER: _ClassVar[int]
    PARENTIBPERCENTAGE_FIELD_NUMBER: _ClassVar[int]
    BROKERPERCENTAGE_FIELD_NUMBER: _ClassVar[int]
    id: int
    name: str
    volume: int
    parentIbPercentage: int
    brokerPercentage: int
    def __init__(self, id: _Optional[int] = ..., name: _Optional[str] = ..., volume: _Optional[int] = ..., parentIbPercentage: _Optional[int] = ..., brokerPercentage: _Optional[int] = ...) -> None: ...

class ProtoMinimumSpreadConstraint(_message.Message):
    __slots__ = ("enabled", "thresholdDigits", "bias")
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    THRESHOLDDIGITS_FIELD_NUMBER: _ClassVar[int]
    BIAS_FIELD_NUMBER: _ClassVar[int]
    enabled: bool
    thresholdDigits: int
    bias: ProtoQuoteType
    def __init__(self, enabled: bool = ..., thresholdDigits: _Optional[int] = ..., bias: _Optional[_Union[ProtoQuoteType, str]] = ...) -> None: ...

class ProtoManagerSymbol(_message.Message):
    __slots__ = ("symbolId", "name", "digits", "pipPosition", "lpEnabled", "enabled", "bidMarkUp", "askMarkUp", "description", "utcLastUpdateTimestamp", "sortingNumber", "measurementUnits", "quoteExpirationTimeout", "minimumSpreadConstraint", "lotSize", "enableShortSelling", "symbolCategoryId", "favorite", "tags", "baseAssetId", "quoteAssetId", "tradingMode", "defaultSwapRollover3Days", "defaultSwapLong", "defaultSwapShort", "defaultLeverageId", "priceLiquidityFeedId", "tradeLiquidityFeedId", "defaultDividendTime", "translation", "scheduleProfileId", "defaultCommissionProfileId", "defaultVolumeProfileId", "defaultExecutionProfileId", "autochartistAlias", "tradingCentralAlias", "defaultProtectionProfileId", "defaultSwapFreeProfileId", "defaultGSLScheduleId", "holidayProfileId", "bbspAlias", "futuresSettings", "defaultTradeNotificationProfileId", "defaultSwapTime", "defaultSwapPeriod")
    SYMBOLID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    DIGITS_FIELD_NUMBER: _ClassVar[int]
    PIPPOSITION_FIELD_NUMBER: _ClassVar[int]
    LPENABLED_FIELD_NUMBER: _ClassVar[int]
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    BIDMARKUP_FIELD_NUMBER: _ClassVar[int]
    ASKMARKUP_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    UTCLASTUPDATETIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    SORTINGNUMBER_FIELD_NUMBER: _ClassVar[int]
    MEASUREMENTUNITS_FIELD_NUMBER: _ClassVar[int]
    QUOTEEXPIRATIONTIMEOUT_FIELD_NUMBER: _ClassVar[int]
    MINIMUMSPREADCONSTRAINT_FIELD_NUMBER: _ClassVar[int]
    LOTSIZE_FIELD_NUMBER: _ClassVar[int]
    ENABLESHORTSELLING_FIELD_NUMBER: _ClassVar[int]
    SYMBOLCATEGORYID_FIELD_NUMBER: _ClassVar[int]
    FAVORITE_FIELD_NUMBER: _ClassVar[int]
    TAGS_FIELD_NUMBER: _ClassVar[int]
    BASEASSETID_FIELD_NUMBER: _ClassVar[int]
    QUOTEASSETID_FIELD_NUMBER: _ClassVar[int]
    TRADINGMODE_FIELD_NUMBER: _ClassVar[int]
    DEFAULTSWAPROLLOVER3DAYS_FIELD_NUMBER: _ClassVar[int]
    DEFAULTSWAPLONG_FIELD_NUMBER: _ClassVar[int]
    DEFAULTSWAPSHORT_FIELD_NUMBER: _ClassVar[int]
    DEFAULTLEVERAGEID_FIELD_NUMBER: _ClassVar[int]
    PRICELIQUIDITYFEEDID_FIELD_NUMBER: _ClassVar[int]
    TRADELIQUIDITYFEEDID_FIELD_NUMBER: _ClassVar[int]
    DEFAULTDIVIDENDTIME_FIELD_NUMBER: _ClassVar[int]
    TRANSLATION_FIELD_NUMBER: _ClassVar[int]
    SCHEDULEPROFILEID_FIELD_NUMBER: _ClassVar[int]
    DEFAULTCOMMISSIONPROFILEID_FIELD_NUMBER: _ClassVar[int]
    DEFAULTVOLUMEPROFILEID_FIELD_NUMBER: _ClassVar[int]
    DEFAULTEXECUTIONPROFILEID_FIELD_NUMBER: _ClassVar[int]
    AUTOCHARTISTALIAS_FIELD_NUMBER: _ClassVar[int]
    TRADINGCENTRALALIAS_FIELD_NUMBER: _ClassVar[int]
    DEFAULTPROTECTIONPROFILEID_FIELD_NUMBER: _ClassVar[int]
    DEFAULTSWAPFREEPROFILEID_FIELD_NUMBER: _ClassVar[int]
    DEFAULTGSLSCHEDULEID_FIELD_NUMBER: _ClassVar[int]
    HOLIDAYPROFILEID_FIELD_NUMBER: _ClassVar[int]
    BBSPALIAS_FIELD_NUMBER: _ClassVar[int]
    FUTURESSETTINGS_FIELD_NUMBER: _ClassVar[int]
    DEFAULTTRADENOTIFICATIONPROFILEID_FIELD_NUMBER: _ClassVar[int]
    DEFAULTSWAPTIME_FIELD_NUMBER: _ClassVar[int]
    DEFAULTSWAPPERIOD_FIELD_NUMBER: _ClassVar[int]
    symbolId: int
    name: str
    digits: int
    pipPosition: int
    lpEnabled: bool
    enabled: bool
    bidMarkUp: int
    askMarkUp: int
    description: str
    utcLastUpdateTimestamp: int
    sortingNumber: float
    measurementUnits: str
    quoteExpirationTimeout: int
    minimumSpreadConstraint: ProtoMinimumSpreadConstraint
    lotSize: int
    enableShortSelling: bool
    symbolCategoryId: int
    favorite: bool
    tags: str
    baseAssetId: int
    quoteAssetId: int
    tradingMode: ProtoTradingMode
    defaultSwapRollover3Days: ProtoDayOfWeek
    defaultSwapLong: float
    defaultSwapShort: float
    defaultLeverageId: int
    priceLiquidityFeedId: int
    tradeLiquidityFeedId: int
    defaultDividendTime: int
    translation: _containers.RepeatedCompositeFieldContainer[ProtoLocalization]
    scheduleProfileId: int
    defaultCommissionProfileId: int
    defaultVolumeProfileId: int
    defaultExecutionProfileId: int
    autochartistAlias: str
    tradingCentralAlias: str
    defaultProtectionProfileId: int
    defaultSwapFreeProfileId: int
    defaultGSLScheduleId: int
    holidayProfileId: int
    bbspAlias: str
    futuresSettings: ProtoFuturesSettings
    defaultTradeNotificationProfileId: int
    defaultSwapTime: int
    defaultSwapPeriod: int
    def __init__(self, symbolId: _Optional[int] = ..., name: _Optional[str] = ..., digits: _Optional[int] = ..., pipPosition: _Optional[int] = ..., lpEnabled: bool = ..., enabled: bool = ..., bidMarkUp: _Optional[int] = ..., askMarkUp: _Optional[int] = ..., description: _Optional[str] = ..., utcLastUpdateTimestamp: _Optional[int] = ..., sortingNumber: _Optional[float] = ..., measurementUnits: _Optional[str] = ..., quoteExpirationTimeout: _Optional[int] = ..., minimumSpreadConstraint: _Optional[_Union[ProtoMinimumSpreadConstraint, _Mapping]] = ..., lotSize: _Optional[int] = ..., enableShortSelling: bool = ..., symbolCategoryId: _Optional[int] = ..., favorite: bool = ..., tags: _Optional[str] = ..., baseAssetId: _Optional[int] = ..., quoteAssetId: _Optional[int] = ..., tradingMode: _Optional[_Union[ProtoTradingMode, str]] = ..., defaultSwapRollover3Days: _Optional[_Union[ProtoDayOfWeek, str]] = ..., defaultSwapLong: _Optional[float] = ..., defaultSwapShort: _Optional[float] = ..., defaultLeverageId: _Optional[int] = ..., priceLiquidityFeedId: _Optional[int] = ..., tradeLiquidityFeedId: _Optional[int] = ..., defaultDividendTime: _Optional[int] = ..., translation: _Optional[_Iterable[_Union[ProtoLocalization, _Mapping]]] = ..., scheduleProfileId: _Optional[int] = ..., defaultCommissionProfileId: _Optional[int] = ..., defaultVolumeProfileId: _Optional[int] = ..., defaultExecutionProfileId: _Optional[int] = ..., autochartistAlias: _Optional[str] = ..., tradingCentralAlias: _Optional[str] = ..., defaultProtectionProfileId: _Optional[int] = ..., defaultSwapFreeProfileId: _Optional[int] = ..., defaultGSLScheduleId: _Optional[int] = ..., holidayProfileId: _Optional[int] = ..., bbspAlias: _Optional[str] = ..., futuresSettings: _Optional[_Union[ProtoFuturesSettings, _Mapping]] = ..., defaultTradeNotificationProfileId: _Optional[int] = ..., defaultSwapTime: _Optional[int] = ..., defaultSwapPeriod: _Optional[int] = ...) -> None: ...

class ProtoArchivedSymbol(_message.Message):
    __slots__ = ("symbolId", "name", "utcLastUpdateTimestamp", "description", "digits", "pipPosition", "lotSize", "measurementUnits", "baseAssetId", "unifiedSymbolId")
    SYMBOLID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    UTCLASTUPDATETIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    DIGITS_FIELD_NUMBER: _ClassVar[int]
    PIPPOSITION_FIELD_NUMBER: _ClassVar[int]
    LOTSIZE_FIELD_NUMBER: _ClassVar[int]
    MEASUREMENTUNITS_FIELD_NUMBER: _ClassVar[int]
    BASEASSETID_FIELD_NUMBER: _ClassVar[int]
    UNIFIEDSYMBOLID_FIELD_NUMBER: _ClassVar[int]
    symbolId: int
    name: str
    utcLastUpdateTimestamp: int
    description: str
    digits: int
    pipPosition: int
    lotSize: int
    measurementUnits: str
    baseAssetId: int
    unifiedSymbolId: int
    def __init__(self, symbolId: _Optional[int] = ..., name: _Optional[str] = ..., utcLastUpdateTimestamp: _Optional[int] = ..., description: _Optional[str] = ..., digits: _Optional[int] = ..., pipPosition: _Optional[int] = ..., lotSize: _Optional[int] = ..., measurementUnits: _Optional[str] = ..., baseAssetId: _Optional[int] = ..., unifiedSymbolId: _Optional[int] = ...) -> None: ...

class ProtoLocalization(_message.Message):
    __slots__ = ("locale", "title")
    LOCALE_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    locale: str
    title: str
    def __init__(self, locale: _Optional[str] = ..., title: _Optional[str] = ...) -> None: ...

class ProtoGroup(_message.Message):
    __slots__ = ("groupId", "name", "enabled", "swapEnabled", "swapAndDividendProfileId", "marginStopout", "description", "utcLastUpdateTimestamp", "priceStreamId", "deleted", "hasAccess", "symbol", "dynamicCommission", "bonusConversionRate", "bonusConvertLots", "bonusConversionRateLots", "isDealingDesk", "maxAutoExecutionSizeProfileId", "blockedChannels", "fairStopOut", "regionId", "copyDisabled", "stopoutDisabled", "inactivityGracePeriod", "inactivityChargePeriod", "inactivityFeeAmount", "copyProvidingDisabled", "legalEntityId", "disablePasswordLogin", "allowWorseGSL", "isFakeSpreadBetting", "negativeBalanceProtection", "allowTraderChangeSO", "sharedAccessEnabled", "negativeBalanceProtectionLimitUsd")
    GROUPID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    SWAPENABLED_FIELD_NUMBER: _ClassVar[int]
    SWAPANDDIVIDENDPROFILEID_FIELD_NUMBER: _ClassVar[int]
    MARGINSTOPOUT_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    UTCLASTUPDATETIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    PRICESTREAMID_FIELD_NUMBER: _ClassVar[int]
    DELETED_FIELD_NUMBER: _ClassVar[int]
    HASACCESS_FIELD_NUMBER: _ClassVar[int]
    SYMBOL_FIELD_NUMBER: _ClassVar[int]
    DYNAMICCOMMISSION_FIELD_NUMBER: _ClassVar[int]
    BONUSCONVERSIONRATE_FIELD_NUMBER: _ClassVar[int]
    BONUSCONVERTLOTS_FIELD_NUMBER: _ClassVar[int]
    BONUSCONVERSIONRATELOTS_FIELD_NUMBER: _ClassVar[int]
    ISDEALINGDESK_FIELD_NUMBER: _ClassVar[int]
    MAXAUTOEXECUTIONSIZEPROFILEID_FIELD_NUMBER: _ClassVar[int]
    BLOCKEDCHANNELS_FIELD_NUMBER: _ClassVar[int]
    FAIRSTOPOUT_FIELD_NUMBER: _ClassVar[int]
    REGIONID_FIELD_NUMBER: _ClassVar[int]
    COPYDISABLED_FIELD_NUMBER: _ClassVar[int]
    STOPOUTDISABLED_FIELD_NUMBER: _ClassVar[int]
    INACTIVITYGRACEPERIOD_FIELD_NUMBER: _ClassVar[int]
    INACTIVITYCHARGEPERIOD_FIELD_NUMBER: _ClassVar[int]
    INACTIVITYFEEAMOUNT_FIELD_NUMBER: _ClassVar[int]
    COPYPROVIDINGDISABLED_FIELD_NUMBER: _ClassVar[int]
    LEGALENTITYID_FIELD_NUMBER: _ClassVar[int]
    DISABLEPASSWORDLOGIN_FIELD_NUMBER: _ClassVar[int]
    ALLOWWORSEGSL_FIELD_NUMBER: _ClassVar[int]
    ISFAKESPREADBETTING_FIELD_NUMBER: _ClassVar[int]
    NEGATIVEBALANCEPROTECTION_FIELD_NUMBER: _ClassVar[int]
    ALLOWTRADERCHANGESO_FIELD_NUMBER: _ClassVar[int]
    SHAREDACCESSENABLED_FIELD_NUMBER: _ClassVar[int]
    NEGATIVEBALANCEPROTECTIONLIMITUSD_FIELD_NUMBER: _ClassVar[int]
    groupId: int
    name: str
    enabled: bool
    swapEnabled: bool
    swapAndDividendProfileId: int
    marginStopout: float
    description: str
    utcLastUpdateTimestamp: int
    priceStreamId: int
    deleted: bool
    hasAccess: bool
    symbol: _containers.RepeatedCompositeFieldContainer[ProtoGroupSymbol]
    dynamicCommission: _containers.RepeatedCompositeFieldContainer[ProtoDynamicCommission]
    bonusConversionRate: int
    bonusConvertLots: bool
    bonusConversionRateLots: int
    isDealingDesk: bool
    maxAutoExecutionSizeProfileId: int
    blockedChannels: str
    fairStopOut: bool
    regionId: int
    copyDisabled: bool
    stopoutDisabled: bool
    inactivityGracePeriod: int
    inactivityChargePeriod: int
    inactivityFeeAmount: int
    copyProvidingDisabled: bool
    legalEntityId: int
    disablePasswordLogin: bool
    allowWorseGSL: bool
    isFakeSpreadBetting: bool
    negativeBalanceProtection: bool
    allowTraderChangeSO: bool
    sharedAccessEnabled: bool
    negativeBalanceProtectionLimitUsd: int
    def __init__(self, groupId: _Optional[int] = ..., name: _Optional[str] = ..., enabled: bool = ..., swapEnabled: bool = ..., swapAndDividendProfileId: _Optional[int] = ..., marginStopout: _Optional[float] = ..., description: _Optional[str] = ..., utcLastUpdateTimestamp: _Optional[int] = ..., priceStreamId: _Optional[int] = ..., deleted: bool = ..., hasAccess: bool = ..., symbol: _Optional[_Iterable[_Union[ProtoGroupSymbol, _Mapping]]] = ..., dynamicCommission: _Optional[_Iterable[_Union[ProtoDynamicCommission, _Mapping]]] = ..., bonusConversionRate: _Optional[int] = ..., bonusConvertLots: bool = ..., bonusConversionRateLots: _Optional[int] = ..., isDealingDesk: bool = ..., maxAutoExecutionSizeProfileId: _Optional[int] = ..., blockedChannels: _Optional[str] = ..., fairStopOut: bool = ..., regionId: _Optional[int] = ..., copyDisabled: bool = ..., stopoutDisabled: bool = ..., inactivityGracePeriod: _Optional[int] = ..., inactivityChargePeriod: _Optional[int] = ..., inactivityFeeAmount: _Optional[int] = ..., copyProvidingDisabled: bool = ..., legalEntityId: _Optional[int] = ..., disablePasswordLogin: bool = ..., allowWorseGSL: bool = ..., isFakeSpreadBetting: bool = ..., negativeBalanceProtection: bool = ..., allowTraderChangeSO: bool = ..., sharedAccessEnabled: bool = ..., negativeBalanceProtectionLimitUsd: _Optional[int] = ...) -> None: ...

class ProtoGroupSymbol(_message.Message):
    __slots__ = ("symbolId", "enabled", "leverageId", "gslScheduleId", "commissionProfileId", "volumeProfileId", "executionProfileId", "protectionProfileId", "swapFreeProfileId", "tradeNotificationProfileId")
    SYMBOLID_FIELD_NUMBER: _ClassVar[int]
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    LEVERAGEID_FIELD_NUMBER: _ClassVar[int]
    GSLSCHEDULEID_FIELD_NUMBER: _ClassVar[int]
    COMMISSIONPROFILEID_FIELD_NUMBER: _ClassVar[int]
    VOLUMEPROFILEID_FIELD_NUMBER: _ClassVar[int]
    EXECUTIONPROFILEID_FIELD_NUMBER: _ClassVar[int]
    PROTECTIONPROFILEID_FIELD_NUMBER: _ClassVar[int]
    SWAPFREEPROFILEID_FIELD_NUMBER: _ClassVar[int]
    TRADENOTIFICATIONPROFILEID_FIELD_NUMBER: _ClassVar[int]
    symbolId: int
    enabled: bool
    leverageId: int
    gslScheduleId: int
    commissionProfileId: int
    volumeProfileId: int
    executionProfileId: int
    protectionProfileId: int
    swapFreeProfileId: int
    tradeNotificationProfileId: int
    def __init__(self, symbolId: _Optional[int] = ..., enabled: bool = ..., leverageId: _Optional[int] = ..., gslScheduleId: _Optional[int] = ..., commissionProfileId: _Optional[int] = ..., volumeProfileId: _Optional[int] = ..., executionProfileId: _Optional[int] = ..., protectionProfileId: _Optional[int] = ..., swapFreeProfileId: _Optional[int] = ..., tradeNotificationProfileId: _Optional[int] = ...) -> None: ...

class ProtoLightGroup(_message.Message):
    __slots__ = ("groupId", "name", "enabled", "swapEnabled", "marginStopout", "description", "priceStreamId", "deleted", "hasAccess", "isDealingDesk", "maxAutoExecutionSizeProfileId", "regionId", "copyDisabled", "copyProvidingDisabled", "isFakeSpreadBetting", "negativeBalanceProtection", "sharedAccessEnabled")
    GROUPID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    SWAPENABLED_FIELD_NUMBER: _ClassVar[int]
    MARGINSTOPOUT_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    PRICESTREAMID_FIELD_NUMBER: _ClassVar[int]
    DELETED_FIELD_NUMBER: _ClassVar[int]
    HASACCESS_FIELD_NUMBER: _ClassVar[int]
    ISDEALINGDESK_FIELD_NUMBER: _ClassVar[int]
    MAXAUTOEXECUTIONSIZEPROFILEID_FIELD_NUMBER: _ClassVar[int]
    REGIONID_FIELD_NUMBER: _ClassVar[int]
    COPYDISABLED_FIELD_NUMBER: _ClassVar[int]
    COPYPROVIDINGDISABLED_FIELD_NUMBER: _ClassVar[int]
    ISFAKESPREADBETTING_FIELD_NUMBER: _ClassVar[int]
    NEGATIVEBALANCEPROTECTION_FIELD_NUMBER: _ClassVar[int]
    SHAREDACCESSENABLED_FIELD_NUMBER: _ClassVar[int]
    groupId: int
    name: str
    enabled: bool
    swapEnabled: bool
    marginStopout: float
    description: str
    priceStreamId: int
    deleted: bool
    hasAccess: bool
    isDealingDesk: bool
    maxAutoExecutionSizeProfileId: int
    regionId: int
    copyDisabled: bool
    copyProvidingDisabled: bool
    isFakeSpreadBetting: bool
    negativeBalanceProtection: bool
    sharedAccessEnabled: bool
    def __init__(self, groupId: _Optional[int] = ..., name: _Optional[str] = ..., enabled: bool = ..., swapEnabled: bool = ..., marginStopout: _Optional[float] = ..., description: _Optional[str] = ..., priceStreamId: _Optional[int] = ..., deleted: bool = ..., hasAccess: bool = ..., isDealingDesk: bool = ..., maxAutoExecutionSizeProfileId: _Optional[int] = ..., regionId: _Optional[int] = ..., copyDisabled: bool = ..., copyProvidingDisabled: bool = ..., isFakeSpreadBetting: bool = ..., negativeBalanceProtection: bool = ..., sharedAccessEnabled: bool = ...) -> None: ...

class ProtoDynamicCommission(_message.Message):
    __slots__ = ("monthlyVolume", "discount")
    MONTHLYVOLUME_FIELD_NUMBER: _ClassVar[int]
    DISCOUNT_FIELD_NUMBER: _ClassVar[int]
    monthlyVolume: int
    discount: int
    def __init__(self, monthlyVolume: _Optional[int] = ..., discount: _Optional[int] = ...) -> None: ...

class ProtoServerSetting(_message.Message):
    __slots__ = ("key", "value")
    KEY_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    key: ProtoServerSettingType
    value: str
    def __init__(self, key: _Optional[_Union[ProtoServerSettingType, str]] = ..., value: _Optional[str] = ...) -> None: ...

class ProtoManager(_message.Message):
    __slots__ = ("managerId", "login", "enabled", "group", "email", "name", "passwordHash", "utcLastUpdateTimestamp", "permission", "deleted", "regionId", "manager", "specificGroupId", "groupMask", "disabledBrokerName", "template", "createTimestamp", "lastLoginTimestamp")
    MANAGERID_FIELD_NUMBER: _ClassVar[int]
    LOGIN_FIELD_NUMBER: _ClassVar[int]
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    GROUP_FIELD_NUMBER: _ClassVar[int]
    EMAIL_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    PASSWORDHASH_FIELD_NUMBER: _ClassVar[int]
    UTCLASTUPDATETIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    PERMISSION_FIELD_NUMBER: _ClassVar[int]
    DELETED_FIELD_NUMBER: _ClassVar[int]
    REGIONID_FIELD_NUMBER: _ClassVar[int]
    MANAGER_FIELD_NUMBER: _ClassVar[int]
    SPECIFICGROUPID_FIELD_NUMBER: _ClassVar[int]
    GROUPMASK_FIELD_NUMBER: _ClassVar[int]
    DISABLEDBROKERNAME_FIELD_NUMBER: _ClassVar[int]
    TEMPLATE_FIELD_NUMBER: _ClassVar[int]
    CREATETIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    LASTLOGINTIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    managerId: int
    login: int
    enabled: bool
    group: _containers.RepeatedScalarFieldContainer[int]
    email: str
    name: str
    passwordHash: str
    utcLastUpdateTimestamp: int
    permission: _containers.RepeatedScalarFieldContainer[ProtoManagerPermission]
    deleted: bool
    regionId: _containers.RepeatedScalarFieldContainer[int]
    manager: _containers.RepeatedScalarFieldContainer[int]
    specificGroupId: _containers.RepeatedScalarFieldContainer[int]
    groupMask: str
    disabledBrokerName: _containers.RepeatedScalarFieldContainer[str]
    template: bool
    createTimestamp: int
    lastLoginTimestamp: int
    def __init__(self, managerId: _Optional[int] = ..., login: _Optional[int] = ..., enabled: bool = ..., group: _Optional[_Iterable[int]] = ..., email: _Optional[str] = ..., name: _Optional[str] = ..., passwordHash: _Optional[str] = ..., utcLastUpdateTimestamp: _Optional[int] = ..., permission: _Optional[_Iterable[_Union[ProtoManagerPermission, str]]] = ..., deleted: bool = ..., regionId: _Optional[_Iterable[int]] = ..., manager: _Optional[_Iterable[int]] = ..., specificGroupId: _Optional[_Iterable[int]] = ..., groupMask: _Optional[str] = ..., disabledBrokerName: _Optional[_Iterable[str]] = ..., template: bool = ..., createTimestamp: _Optional[int] = ..., lastLoginTimestamp: _Optional[int] = ...) -> None: ...

class ProtoCountry(_message.Message):
    __slots__ = ("countryId", "name", "countryA2Code")
    COUNTRYID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    COUNTRYA2CODE_FIELD_NUMBER: _ClassVar[int]
    countryId: int
    name: str
    countryA2Code: str
    def __init__(self, countryId: _Optional[int] = ..., name: _Optional[str] = ..., countryA2Code: _Optional[str] = ...) -> None: ...

class ProtoExposureSymbolRecord(_message.Message):
    __slots__ = ("symbolId", "bookType", "positionCount", "buyVolume", "sellVolume", "buyVwap", "sellVwap")
    SYMBOLID_FIELD_NUMBER: _ClassVar[int]
    BOOKTYPE_FIELD_NUMBER: _ClassVar[int]
    POSITIONCOUNT_FIELD_NUMBER: _ClassVar[int]
    BUYVOLUME_FIELD_NUMBER: _ClassVar[int]
    SELLVOLUME_FIELD_NUMBER: _ClassVar[int]
    BUYVWAP_FIELD_NUMBER: _ClassVar[int]
    SELLVWAP_FIELD_NUMBER: _ClassVar[int]
    symbolId: int
    bookType: ProtoBookType
    positionCount: int
    buyVolume: int
    sellVolume: int
    buyVwap: float
    sellVwap: float
    def __init__(self, symbolId: _Optional[int] = ..., bookType: _Optional[_Union[ProtoBookType, str]] = ..., positionCount: _Optional[int] = ..., buyVolume: _Optional[int] = ..., sellVolume: _Optional[int] = ..., buyVwap: _Optional[float] = ..., sellVwap: _Optional[float] = ...) -> None: ...

class ProtoAsset(_message.Message):
    __slots__ = ("assetId", "name", "description", "type", "depositAsset", "depositable", "displayName", "major", "digits", "calendarAlias")
    ASSETID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    DEPOSITASSET_FIELD_NUMBER: _ClassVar[int]
    DEPOSITABLE_FIELD_NUMBER: _ClassVar[int]
    DISPLAYNAME_FIELD_NUMBER: _ClassVar[int]
    MAJOR_FIELD_NUMBER: _ClassVar[int]
    DIGITS_FIELD_NUMBER: _ClassVar[int]
    CALENDARALIAS_FIELD_NUMBER: _ClassVar[int]
    assetId: int
    name: str
    description: str
    type: ProtoAssetType
    depositAsset: bool
    depositable: bool
    displayName: str
    major: bool
    digits: int
    calendarAlias: str
    def __init__(self, assetId: _Optional[int] = ..., name: _Optional[str] = ..., description: _Optional[str] = ..., type: _Optional[_Union[ProtoAssetType, str]] = ..., depositAsset: bool = ..., depositable: bool = ..., displayName: _Optional[str] = ..., major: bool = ..., digits: _Optional[int] = ..., calendarAlias: _Optional[str] = ...) -> None: ...

class ProtoPriceStream(_message.Message):
    __slots__ = ("priceStreamId", "name", "description", "deleted", "utcLastUpdateTimestamp", "priceStreamSymbol")
    PRICESTREAMID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    DELETED_FIELD_NUMBER: _ClassVar[int]
    UTCLASTUPDATETIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    PRICESTREAMSYMBOL_FIELD_NUMBER: _ClassVar[int]
    priceStreamId: int
    name: str
    description: str
    deleted: bool
    utcLastUpdateTimestamp: int
    priceStreamSymbol: _containers.RepeatedCompositeFieldContainer[ProtoPriceStreamSymbol]
    def __init__(self, priceStreamId: _Optional[int] = ..., name: _Optional[str] = ..., description: _Optional[str] = ..., deleted: bool = ..., utcLastUpdateTimestamp: _Optional[int] = ..., priceStreamSymbol: _Optional[_Iterable[_Union[ProtoPriceStreamSymbol, _Mapping]]] = ...) -> None: ...

class ProtoPriceStreamSymbol(_message.Message):
    __slots__ = ("symbolId", "bidMarkup", "askMarkup", "markupIsRelative")
    SYMBOLID_FIELD_NUMBER: _ClassVar[int]
    BIDMARKUP_FIELD_NUMBER: _ClassVar[int]
    ASKMARKUP_FIELD_NUMBER: _ClassVar[int]
    MARKUPISRELATIVE_FIELD_NUMBER: _ClassVar[int]
    symbolId: int
    bidMarkup: int
    askMarkup: int
    markupIsRelative: bool
    def __init__(self, symbolId: _Optional[int] = ..., bidMarkup: _Optional[int] = ..., askMarkup: _Optional[int] = ..., markupIsRelative: bool = ...) -> None: ...

class ProtoInterval(_message.Message):
    __slots__ = ("startSecond", "endSecond", "isGlobalSessionStart", "isGlobalSessionEnd")
    STARTSECOND_FIELD_NUMBER: _ClassVar[int]
    ENDSECOND_FIELD_NUMBER: _ClassVar[int]
    ISGLOBALSESSIONSTART_FIELD_NUMBER: _ClassVar[int]
    ISGLOBALSESSIONEND_FIELD_NUMBER: _ClassVar[int]
    startSecond: int
    endSecond: int
    isGlobalSessionStart: bool
    isGlobalSessionEnd: bool
    def __init__(self, startSecond: _Optional[int] = ..., endSecond: _Optional[int] = ..., isGlobalSessionStart: bool = ..., isGlobalSessionEnd: bool = ...) -> None: ...

class ProtoLiquidityFeedSymbol(_message.Message):
    __slots__ = ("symbolId", "priceAlias", "tradeAlias", "liquidityFeedSymbolId", "liquidityFeedId", "sendInLots", "dealExpirationTimeout", "noQuoteTimeout", "lpLotSize", "product")
    SYMBOLID_FIELD_NUMBER: _ClassVar[int]
    PRICEALIAS_FIELD_NUMBER: _ClassVar[int]
    TRADEALIAS_FIELD_NUMBER: _ClassVar[int]
    LIQUIDITYFEEDSYMBOLID_FIELD_NUMBER: _ClassVar[int]
    LIQUIDITYFEEDID_FIELD_NUMBER: _ClassVar[int]
    SENDINLOTS_FIELD_NUMBER: _ClassVar[int]
    DEALEXPIRATIONTIMEOUT_FIELD_NUMBER: _ClassVar[int]
    NOQUOTETIMEOUT_FIELD_NUMBER: _ClassVar[int]
    LPLOTSIZE_FIELD_NUMBER: _ClassVar[int]
    PRODUCT_FIELD_NUMBER: _ClassVar[int]
    symbolId: int
    priceAlias: str
    tradeAlias: str
    liquidityFeedSymbolId: int
    liquidityFeedId: int
    sendInLots: bool
    dealExpirationTimeout: int
    noQuoteTimeout: int
    lpLotSize: int
    product: int
    def __init__(self, symbolId: _Optional[int] = ..., priceAlias: _Optional[str] = ..., tradeAlias: _Optional[str] = ..., liquidityFeedSymbolId: _Optional[int] = ..., liquidityFeedId: _Optional[int] = ..., sendInLots: bool = ..., dealExpirationTimeout: _Optional[int] = ..., noQuoteTimeout: _Optional[int] = ..., lpLotSize: _Optional[int] = ..., product: _Optional[int] = ...) -> None: ...

class ProtoLiquidityFeedFIXSettings(_message.Message):
    __slots__ = ("login", "socketHost", "socketPort", "senderCompId", "targetCompId", "timezone", "sessionStartDay", "sessionStartTime", "sessionEndDay", "sessionEndTime")
    LOGIN_FIELD_NUMBER: _ClassVar[int]
    SOCKETHOST_FIELD_NUMBER: _ClassVar[int]
    SOCKETPORT_FIELD_NUMBER: _ClassVar[int]
    SENDERCOMPID_FIELD_NUMBER: _ClassVar[int]
    TARGETCOMPID_FIELD_NUMBER: _ClassVar[int]
    TIMEZONE_FIELD_NUMBER: _ClassVar[int]
    SESSIONSTARTDAY_FIELD_NUMBER: _ClassVar[int]
    SESSIONSTARTTIME_FIELD_NUMBER: _ClassVar[int]
    SESSIONENDDAY_FIELD_NUMBER: _ClassVar[int]
    SESSIONENDTIME_FIELD_NUMBER: _ClassVar[int]
    login: str
    socketHost: str
    socketPort: int
    senderCompId: str
    targetCompId: str
    timezone: str
    sessionStartDay: ProtoDayOfWeek
    sessionStartTime: str
    sessionEndDay: ProtoDayOfWeek
    sessionEndTime: str
    def __init__(self, login: _Optional[str] = ..., socketHost: _Optional[str] = ..., socketPort: _Optional[int] = ..., senderCompId: _Optional[str] = ..., targetCompId: _Optional[str] = ..., timezone: _Optional[str] = ..., sessionStartDay: _Optional[_Union[ProtoDayOfWeek, str]] = ..., sessionStartTime: _Optional[str] = ..., sessionEndDay: _Optional[_Union[ProtoDayOfWeek, str]] = ..., sessionEndTime: _Optional[str] = ...) -> None: ...

class ProtoLiquidityFeed(_message.Message):
    __slots__ = ("liquidityFeedId", "type", "name", "configurationSuffix", "enabled", "pricingFIXSettings", "tradingFIXSettings")
    LIQUIDITYFEEDID_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    CONFIGURATIONSUFFIX_FIELD_NUMBER: _ClassVar[int]
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    PRICINGFIXSETTINGS_FIELD_NUMBER: _ClassVar[int]
    TRADINGFIXSETTINGS_FIELD_NUMBER: _ClassVar[int]
    liquidityFeedId: int
    type: str
    name: str
    configurationSuffix: str
    enabled: bool
    pricingFIXSettings: ProtoLiquidityFeedFIXSettings
    tradingFIXSettings: ProtoLiquidityFeedFIXSettings
    def __init__(self, liquidityFeedId: _Optional[int] = ..., type: _Optional[str] = ..., name: _Optional[str] = ..., configurationSuffix: _Optional[str] = ..., enabled: bool = ..., pricingFIXSettings: _Optional[_Union[ProtoLiquidityFeedFIXSettings, _Mapping]] = ..., tradingFIXSettings: _Optional[_Union[ProtoLiquidityFeedFIXSettings, _Mapping]] = ...) -> None: ...

class ProtoDeal(_message.Message):
    __slots__ = ("dealId", "orderId", "positionId", "traderId", "volume", "filledVolume", "symbolId", "createTimestamp", "executionTimestamp", "utcLastUpdateTimestamp", "executionPrice", "limitPrice", "tradeSide", "dealStatus", "dealType", "marginRate", "commission", "clientRequestId", "bookType", "lpExecutionPrice", "lpOrderId", "label", "channel", "comment", "priceSnapshotId", "baseToUsdConversionRate", "feedId", "closePositionDetail", "serverOrderId", "introducingBrokerCommission", "pocketCommission", "pocketMarkup", "introducedByBrokerId", "mirroringCommission", "measurementUnits", "lotSize", "markup", "innerMirroringFee", "totalVolumeInUsd", "spreadBetting", "stake", "desiredVWAP", "marketVWAP", "tolerance", "rejectReason", "manual", "filledEurVolume", "filledGbpVolume", "equity", "moneyDigits")
    DEALID_FIELD_NUMBER: _ClassVar[int]
    ORDERID_FIELD_NUMBER: _ClassVar[int]
    POSITIONID_FIELD_NUMBER: _ClassVar[int]
    TRADERID_FIELD_NUMBER: _ClassVar[int]
    VOLUME_FIELD_NUMBER: _ClassVar[int]
    FILLEDVOLUME_FIELD_NUMBER: _ClassVar[int]
    SYMBOLID_FIELD_NUMBER: _ClassVar[int]
    CREATETIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    EXECUTIONTIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    UTCLASTUPDATETIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    EXECUTIONPRICE_FIELD_NUMBER: _ClassVar[int]
    LIMITPRICE_FIELD_NUMBER: _ClassVar[int]
    TRADESIDE_FIELD_NUMBER: _ClassVar[int]
    DEALSTATUS_FIELD_NUMBER: _ClassVar[int]
    DEALTYPE_FIELD_NUMBER: _ClassVar[int]
    MARGINRATE_FIELD_NUMBER: _ClassVar[int]
    COMMISSION_FIELD_NUMBER: _ClassVar[int]
    CLIENTREQUESTID_FIELD_NUMBER: _ClassVar[int]
    BOOKTYPE_FIELD_NUMBER: _ClassVar[int]
    LPEXECUTIONPRICE_FIELD_NUMBER: _ClassVar[int]
    LPORDERID_FIELD_NUMBER: _ClassVar[int]
    LABEL_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_FIELD_NUMBER: _ClassVar[int]
    COMMENT_FIELD_NUMBER: _ClassVar[int]
    PRICESNAPSHOTID_FIELD_NUMBER: _ClassVar[int]
    BASETOUSDCONVERSIONRATE_FIELD_NUMBER: _ClassVar[int]
    FEEDID_FIELD_NUMBER: _ClassVar[int]
    CLOSEPOSITIONDETAIL_FIELD_NUMBER: _ClassVar[int]
    SERVERORDERID_FIELD_NUMBER: _ClassVar[int]
    INTRODUCINGBROKERCOMMISSION_FIELD_NUMBER: _ClassVar[int]
    POCKETCOMMISSION_FIELD_NUMBER: _ClassVar[int]
    POCKETMARKUP_FIELD_NUMBER: _ClassVar[int]
    INTRODUCEDBYBROKERID_FIELD_NUMBER: _ClassVar[int]
    MIRRORINGCOMMISSION_FIELD_NUMBER: _ClassVar[int]
    MEASUREMENTUNITS_FIELD_NUMBER: _ClassVar[int]
    LOTSIZE_FIELD_NUMBER: _ClassVar[int]
    MARKUP_FIELD_NUMBER: _ClassVar[int]
    INNERMIRRORINGFEE_FIELD_NUMBER: _ClassVar[int]
    TOTALVOLUMEINUSD_FIELD_NUMBER: _ClassVar[int]
    SPREADBETTING_FIELD_NUMBER: _ClassVar[int]
    STAKE_FIELD_NUMBER: _ClassVar[int]
    DESIREDVWAP_FIELD_NUMBER: _ClassVar[int]
    MARKETVWAP_FIELD_NUMBER: _ClassVar[int]
    TOLERANCE_FIELD_NUMBER: _ClassVar[int]
    REJECTREASON_FIELD_NUMBER: _ClassVar[int]
    MANUAL_FIELD_NUMBER: _ClassVar[int]
    FILLEDEURVOLUME_FIELD_NUMBER: _ClassVar[int]
    FILLEDGBPVOLUME_FIELD_NUMBER: _ClassVar[int]
    EQUITY_FIELD_NUMBER: _ClassVar[int]
    MONEYDIGITS_FIELD_NUMBER: _ClassVar[int]
    dealId: int
    orderId: int
    positionId: int
    traderId: int
    volume: int
    filledVolume: int
    symbolId: int
    createTimestamp: int
    executionTimestamp: int
    utcLastUpdateTimestamp: int
    executionPrice: float
    limitPrice: float
    tradeSide: ProtoTradeSide
    dealStatus: ProtoDealStatus
    dealType: ProtoDealType
    marginRate: float
    commission: int
    clientRequestId: str
    bookType: ProtoBookType
    lpExecutionPrice: float
    lpOrderId: str
    label: str
    channel: str
    comment: str
    priceSnapshotId: int
    baseToUsdConversionRate: float
    feedId: int
    closePositionDetail: ProtoClosePositionDetail
    serverOrderId: str
    introducingBrokerCommission: int
    pocketCommission: int
    pocketMarkup: int
    introducedByBrokerId: int
    mirroringCommission: int
    measurementUnits: str
    lotSize: int
    markup: int
    innerMirroringFee: bool
    totalVolumeInUsd: int
    spreadBetting: bool
    stake: int
    desiredVWAP: float
    marketVWAP: float
    tolerance: int
    rejectReason: str
    manual: bool
    filledEurVolume: int
    filledGbpVolume: int
    equity: int
    moneyDigits: int
    def __init__(self, dealId: _Optional[int] = ..., orderId: _Optional[int] = ..., positionId: _Optional[int] = ..., traderId: _Optional[int] = ..., volume: _Optional[int] = ..., filledVolume: _Optional[int] = ..., symbolId: _Optional[int] = ..., createTimestamp: _Optional[int] = ..., executionTimestamp: _Optional[int] = ..., utcLastUpdateTimestamp: _Optional[int] = ..., executionPrice: _Optional[float] = ..., limitPrice: _Optional[float] = ..., tradeSide: _Optional[_Union[ProtoTradeSide, str]] = ..., dealStatus: _Optional[_Union[ProtoDealStatus, str]] = ..., dealType: _Optional[_Union[ProtoDealType, str]] = ..., marginRate: _Optional[float] = ..., commission: _Optional[int] = ..., clientRequestId: _Optional[str] = ..., bookType: _Optional[_Union[ProtoBookType, str]] = ..., lpExecutionPrice: _Optional[float] = ..., lpOrderId: _Optional[str] = ..., label: _Optional[str] = ..., channel: _Optional[str] = ..., comment: _Optional[str] = ..., priceSnapshotId: _Optional[int] = ..., baseToUsdConversionRate: _Optional[float] = ..., feedId: _Optional[int] = ..., closePositionDetail: _Optional[_Union[ProtoClosePositionDetail, _Mapping]] = ..., serverOrderId: _Optional[str] = ..., introducingBrokerCommission: _Optional[int] = ..., pocketCommission: _Optional[int] = ..., pocketMarkup: _Optional[int] = ..., introducedByBrokerId: _Optional[int] = ..., mirroringCommission: _Optional[int] = ..., measurementUnits: _Optional[str] = ..., lotSize: _Optional[int] = ..., markup: _Optional[int] = ..., innerMirroringFee: bool = ..., totalVolumeInUsd: _Optional[int] = ..., spreadBetting: bool = ..., stake: _Optional[int] = ..., desiredVWAP: _Optional[float] = ..., marketVWAP: _Optional[float] = ..., tolerance: _Optional[int] = ..., rejectReason: _Optional[str] = ..., manual: bool = ..., filledEurVolume: _Optional[int] = ..., filledGbpVolume: _Optional[int] = ..., equity: _Optional[int] = ..., moneyDigits: _Optional[int] = ...) -> None: ...

class ProtoLightClosingDeal(_message.Message):
    __slots__ = ("dealId", "orderId", "positionId", "volume", "filledVolume", "symbolId", "createTimestamp", "executionTimestamp", "executionPrice", "tradeSide", "dealStatus", "dealType", "commission", "label", "channel", "comment", "priceSnapshotId", "baseToUsdConversionRate", "closePositionDetail", "introducingBrokerCommission", "mirroringCommission", "lotSize", "stake", "offsetDeals", "moneyDigits", "marginRate")
    DEALID_FIELD_NUMBER: _ClassVar[int]
    ORDERID_FIELD_NUMBER: _ClassVar[int]
    POSITIONID_FIELD_NUMBER: _ClassVar[int]
    VOLUME_FIELD_NUMBER: _ClassVar[int]
    FILLEDVOLUME_FIELD_NUMBER: _ClassVar[int]
    SYMBOLID_FIELD_NUMBER: _ClassVar[int]
    CREATETIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    EXECUTIONTIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    EXECUTIONPRICE_FIELD_NUMBER: _ClassVar[int]
    TRADESIDE_FIELD_NUMBER: _ClassVar[int]
    DEALSTATUS_FIELD_NUMBER: _ClassVar[int]
    DEALTYPE_FIELD_NUMBER: _ClassVar[int]
    COMMISSION_FIELD_NUMBER: _ClassVar[int]
    LABEL_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_FIELD_NUMBER: _ClassVar[int]
    COMMENT_FIELD_NUMBER: _ClassVar[int]
    PRICESNAPSHOTID_FIELD_NUMBER: _ClassVar[int]
    BASETOUSDCONVERSIONRATE_FIELD_NUMBER: _ClassVar[int]
    CLOSEPOSITIONDETAIL_FIELD_NUMBER: _ClassVar[int]
    INTRODUCINGBROKERCOMMISSION_FIELD_NUMBER: _ClassVar[int]
    MIRRORINGCOMMISSION_FIELD_NUMBER: _ClassVar[int]
    LOTSIZE_FIELD_NUMBER: _ClassVar[int]
    STAKE_FIELD_NUMBER: _ClassVar[int]
    OFFSETDEALS_FIELD_NUMBER: _ClassVar[int]
    MONEYDIGITS_FIELD_NUMBER: _ClassVar[int]
    MARGINRATE_FIELD_NUMBER: _ClassVar[int]
    dealId: int
    orderId: int
    positionId: int
    volume: int
    filledVolume: int
    symbolId: int
    createTimestamp: int
    executionTimestamp: int
    executionPrice: float
    tradeSide: ProtoTradeSide
    dealStatus: ProtoDealStatus
    dealType: ProtoDealType
    commission: int
    label: str
    channel: str
    comment: str
    priceSnapshotId: int
    baseToUsdConversionRate: float
    closePositionDetail: ProtoLightClosePositionDetail
    introducingBrokerCommission: int
    mirroringCommission: int
    lotSize: int
    stake: int
    offsetDeals: _containers.RepeatedCompositeFieldContainer[ProtoLightOffsetDeal]
    moneyDigits: int
    marginRate: float
    def __init__(self, dealId: _Optional[int] = ..., orderId: _Optional[int] = ..., positionId: _Optional[int] = ..., volume: _Optional[int] = ..., filledVolume: _Optional[int] = ..., symbolId: _Optional[int] = ..., createTimestamp: _Optional[int] = ..., executionTimestamp: _Optional[int] = ..., executionPrice: _Optional[float] = ..., tradeSide: _Optional[_Union[ProtoTradeSide, str]] = ..., dealStatus: _Optional[_Union[ProtoDealStatus, str]] = ..., dealType: _Optional[_Union[ProtoDealType, str]] = ..., commission: _Optional[int] = ..., label: _Optional[str] = ..., channel: _Optional[str] = ..., comment: _Optional[str] = ..., priceSnapshotId: _Optional[int] = ..., baseToUsdConversionRate: _Optional[float] = ..., closePositionDetail: _Optional[_Union[ProtoLightClosePositionDetail, _Mapping]] = ..., introducingBrokerCommission: _Optional[int] = ..., mirroringCommission: _Optional[int] = ..., lotSize: _Optional[int] = ..., stake: _Optional[int] = ..., offsetDeals: _Optional[_Iterable[_Union[ProtoLightOffsetDeal, _Mapping]]] = ..., moneyDigits: _Optional[int] = ..., marginRate: _Optional[float] = ...) -> None: ...

class ProtoLightClosePositionDetail(_message.Message):
    __slots__ = ("entryPrice", "profit", "swap", "commission", "balance", "quoteToDepositConversionRate", "closedVolume", "balanceVersion", "introducingBrokerCommission", "mirroringCommission", "minEquity", "maxEquity", "offsetDealTimestamp", "closedStake", "moneyDigits", "pnlConversionFee")
    ENTRYPRICE_FIELD_NUMBER: _ClassVar[int]
    PROFIT_FIELD_NUMBER: _ClassVar[int]
    SWAP_FIELD_NUMBER: _ClassVar[int]
    COMMISSION_FIELD_NUMBER: _ClassVar[int]
    BALANCE_FIELD_NUMBER: _ClassVar[int]
    QUOTETODEPOSITCONVERSIONRATE_FIELD_NUMBER: _ClassVar[int]
    CLOSEDVOLUME_FIELD_NUMBER: _ClassVar[int]
    BALANCEVERSION_FIELD_NUMBER: _ClassVar[int]
    INTRODUCINGBROKERCOMMISSION_FIELD_NUMBER: _ClassVar[int]
    MIRRORINGCOMMISSION_FIELD_NUMBER: _ClassVar[int]
    MINEQUITY_FIELD_NUMBER: _ClassVar[int]
    MAXEQUITY_FIELD_NUMBER: _ClassVar[int]
    OFFSETDEALTIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    CLOSEDSTAKE_FIELD_NUMBER: _ClassVar[int]
    MONEYDIGITS_FIELD_NUMBER: _ClassVar[int]
    PNLCONVERSIONFEE_FIELD_NUMBER: _ClassVar[int]
    entryPrice: float
    profit: int
    swap: int
    commission: int
    balance: int
    quoteToDepositConversionRate: float
    closedVolume: int
    balanceVersion: int
    introducingBrokerCommission: int
    mirroringCommission: int
    minEquity: int
    maxEquity: int
    offsetDealTimestamp: int
    closedStake: int
    moneyDigits: int
    pnlConversionFee: int
    def __init__(self, entryPrice: _Optional[float] = ..., profit: _Optional[int] = ..., swap: _Optional[int] = ..., commission: _Optional[int] = ..., balance: _Optional[int] = ..., quoteToDepositConversionRate: _Optional[float] = ..., closedVolume: _Optional[int] = ..., balanceVersion: _Optional[int] = ..., introducingBrokerCommission: _Optional[int] = ..., mirroringCommission: _Optional[int] = ..., minEquity: _Optional[int] = ..., maxEquity: _Optional[int] = ..., offsetDealTimestamp: _Optional[int] = ..., closedStake: _Optional[int] = ..., moneyDigits: _Optional[int] = ..., pnlConversionFee: _Optional[int] = ...) -> None: ...

class ProtoLightOffsetDeal(_message.Message):
    __slots__ = ("dealId", "filledVolume", "executionTimestamp", "executionPrice", "stake")
    DEALID_FIELD_NUMBER: _ClassVar[int]
    FILLEDVOLUME_FIELD_NUMBER: _ClassVar[int]
    EXECUTIONTIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    EXECUTIONPRICE_FIELD_NUMBER: _ClassVar[int]
    STAKE_FIELD_NUMBER: _ClassVar[int]
    dealId: int
    filledVolume: int
    executionTimestamp: int
    executionPrice: float
    stake: int
    def __init__(self, dealId: _Optional[int] = ..., filledVolume: _Optional[int] = ..., executionTimestamp: _Optional[int] = ..., executionPrice: _Optional[float] = ..., stake: _Optional[int] = ...) -> None: ...

class ProtoAssetClass(_message.Message):
    __slots__ = ("id", "name", "sortingNumber", "defaultLots")
    ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    SORTINGNUMBER_FIELD_NUMBER: _ClassVar[int]
    DEFAULTLOTS_FIELD_NUMBER: _ClassVar[int]
    id: int
    name: str
    sortingNumber: float
    defaultLots: bool
    def __init__(self, id: _Optional[int] = ..., name: _Optional[str] = ..., sortingNumber: _Optional[float] = ..., defaultLots: bool = ...) -> None: ...

class ProtoDealOffset(_message.Message):
    __slots__ = ("dealId", "volume", "stake", "executionTimestamp", "executionPrice")
    DEALID_FIELD_NUMBER: _ClassVar[int]
    VOLUME_FIELD_NUMBER: _ClassVar[int]
    STAKE_FIELD_NUMBER: _ClassVar[int]
    EXECUTIONTIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    EXECUTIONPRICE_FIELD_NUMBER: _ClassVar[int]
    dealId: int
    volume: int
    stake: int
    executionTimestamp: int
    executionPrice: float
    def __init__(self, dealId: _Optional[int] = ..., volume: _Optional[int] = ..., stake: _Optional[int] = ..., executionTimestamp: _Optional[int] = ..., executionPrice: _Optional[float] = ...) -> None: ...

class ProtoStopLossTakeProfitChangeRecord(_message.Message):
    __slots__ = ("newStopLoss", "newTakeProfit", "createTimestamp", "orderId")
    NEWSTOPLOSS_FIELD_NUMBER: _ClassVar[int]
    NEWTAKEPROFIT_FIELD_NUMBER: _ClassVar[int]
    CREATETIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    ORDERID_FIELD_NUMBER: _ClassVar[int]
    newStopLoss: float
    newTakeProfit: float
    createTimestamp: int
    orderId: int
    def __init__(self, newStopLoss: _Optional[float] = ..., newTakeProfit: _Optional[float] = ..., createTimestamp: _Optional[int] = ..., orderId: _Optional[int] = ...) -> None: ...

class ProtoSwapCalculationRecord(_message.Message):
    __slots__ = ("chargedSwap", "currentSwap", "createTimestamp", "depositCurrency", "moneyDigits")
    CHARGEDSWAP_FIELD_NUMBER: _ClassVar[int]
    CURRENTSWAP_FIELD_NUMBER: _ClassVar[int]
    CREATETIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    DEPOSITCURRENCY_FIELD_NUMBER: _ClassVar[int]
    MONEYDIGITS_FIELD_NUMBER: _ClassVar[int]
    chargedSwap: int
    currentSwap: int
    createTimestamp: int
    depositCurrency: str
    moneyDigits: int
    def __init__(self, chargedSwap: _Optional[int] = ..., currentSwap: _Optional[int] = ..., createTimestamp: _Optional[int] = ..., depositCurrency: _Optional[str] = ..., moneyDigits: _Optional[int] = ...) -> None: ...

class ProtoTraderSessionInfo(_message.Message):
    __slots__ = ("sessionId", "traderId", "proxyId", "geoInfo", "applicationType")
    SESSIONID_FIELD_NUMBER: _ClassVar[int]
    TRADERID_FIELD_NUMBER: _ClassVar[int]
    PROXYID_FIELD_NUMBER: _ClassVar[int]
    GEOINFO_FIELD_NUMBER: _ClassVar[int]
    APPLICATIONTYPE_FIELD_NUMBER: _ClassVar[int]
    sessionId: int
    traderId: int
    proxyId: str
    geoInfo: _CommonModelMessages_External_pb2.ProtoGeoInfo
    applicationType: str
    def __init__(self, sessionId: _Optional[int] = ..., traderId: _Optional[int] = ..., proxyId: _Optional[str] = ..., geoInfo: _Optional[_Union[_CommonModelMessages_External_pb2.ProtoGeoInfo, _Mapping]] = ..., applicationType: _Optional[str] = ...) -> None: ...

class ProtoSymbolCategory(_message.Message):
    __slots__ = ("id", "assetClassId", "name", "color", "sortingNumber", "expanded", "isDefault", "isDomEnabled")
    ID_FIELD_NUMBER: _ClassVar[int]
    ASSETCLASSID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    COLOR_FIELD_NUMBER: _ClassVar[int]
    SORTINGNUMBER_FIELD_NUMBER: _ClassVar[int]
    EXPANDED_FIELD_NUMBER: _ClassVar[int]
    ISDEFAULT_FIELD_NUMBER: _ClassVar[int]
    ISDOMENABLED_FIELD_NUMBER: _ClassVar[int]
    id: int
    assetClassId: int
    name: str
    color: str
    sortingNumber: float
    expanded: bool
    isDefault: bool
    isDomEnabled: bool
    def __init__(self, id: _Optional[int] = ..., assetClassId: _Optional[int] = ..., name: _Optional[str] = ..., color: _Optional[str] = ..., sortingNumber: _Optional[float] = ..., expanded: bool = ..., isDefault: bool = ..., isDomEnabled: bool = ...) -> None: ...

class ProtoMaxAutoExecutionSizeSymbol(_message.Message):
    __slots__ = ("symbolId", "maxAutoExecutionSize")
    SYMBOLID_FIELD_NUMBER: _ClassVar[int]
    MAXAUTOEXECUTIONSIZE_FIELD_NUMBER: _ClassVar[int]
    symbolId: int
    maxAutoExecutionSize: int
    def __init__(self, symbolId: _Optional[int] = ..., maxAutoExecutionSize: _Optional[int] = ...) -> None: ...

class ProtoMaxAutoExecutionSizeProfile(_message.Message):
    __slots__ = ("profileId", "name", "description", "symbol")
    PROFILEID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    SYMBOL_FIELD_NUMBER: _ClassVar[int]
    profileId: int
    name: str
    description: str
    symbol: _containers.RepeatedCompositeFieldContainer[ProtoMaxAutoExecutionSizeSymbol]
    def __init__(self, profileId: _Optional[int] = ..., name: _Optional[str] = ..., description: _Optional[str] = ..., symbol: _Optional[_Iterable[_Union[ProtoMaxAutoExecutionSizeSymbol, _Mapping]]] = ...) -> None: ...

class ProtoDealingSymbol(_message.Message):
    __slots__ = ("symbolId", "alwaysManual")
    SYMBOLID_FIELD_NUMBER: _ClassVar[int]
    ALWAYSMANUAL_FIELD_NUMBER: _ClassVar[int]
    symbolId: int
    alwaysManual: bool
    def __init__(self, symbolId: _Optional[int] = ..., alwaysManual: bool = ...) -> None: ...

class ProtoManualDeal(_message.Message):
    __slots__ = ("traderId", "traderLogin", "traderName", "positionId", "symbolId", "orderId", "orderType", "tradeSide", "bookType", "closingOrder", "guaranteedStopLoss", "checkTolerance", "limitPrice", "desiredVWAP", "dealId", "volume", "stake", "triggerPrice", "groupId", "reason", "timestamp", "managerId", "managerLogin", "markup", "stopOut", "closeWithPID", "depositAssetId")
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
    REASON_FIELD_NUMBER: _ClassVar[int]
    TIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    MANAGERID_FIELD_NUMBER: _ClassVar[int]
    MANAGERLOGIN_FIELD_NUMBER: _ClassVar[int]
    MARKUP_FIELD_NUMBER: _ClassVar[int]
    STOPOUT_FIELD_NUMBER: _ClassVar[int]
    CLOSEWITHPID_FIELD_NUMBER: _ClassVar[int]
    DEPOSITASSETID_FIELD_NUMBER: _ClassVar[int]
    traderId: int
    traderLogin: int
    traderName: str
    positionId: int
    symbolId: int
    orderId: int
    orderType: ProtoOrderType
    tradeSide: ProtoTradeSide
    bookType: ProtoBookType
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
    reason: ProtoManualDealReason
    timestamp: int
    managerId: int
    managerLogin: int
    markup: int
    stopOut: bool
    closeWithPID: int
    depositAssetId: int
    def __init__(self, traderId: _Optional[int] = ..., traderLogin: _Optional[int] = ..., traderName: _Optional[str] = ..., positionId: _Optional[int] = ..., symbolId: _Optional[int] = ..., orderId: _Optional[int] = ..., orderType: _Optional[_Union[ProtoOrderType, str]] = ..., tradeSide: _Optional[_Union[ProtoTradeSide, str]] = ..., bookType: _Optional[_Union[ProtoBookType, str]] = ..., closingOrder: bool = ..., guaranteedStopLoss: bool = ..., checkTolerance: bool = ..., limitPrice: _Optional[int] = ..., desiredVWAP: _Optional[int] = ..., dealId: _Optional[int] = ..., volume: _Optional[int] = ..., stake: _Optional[int] = ..., triggerPrice: _Optional[int] = ..., groupId: _Optional[int] = ..., reason: _Optional[_Union[ProtoManualDealReason, str]] = ..., timestamp: _Optional[int] = ..., managerId: _Optional[int] = ..., managerLogin: _Optional[int] = ..., markup: _Optional[int] = ..., stopOut: bool = ..., closeWithPID: _Optional[int] = ..., depositAssetId: _Optional[int] = ...) -> None: ...

class ProtoLightSymbol(_message.Message):
    __slots__ = ("id", "symbolCategoryId", "sortingNumber", "name", "description", "tags", "favorite", "enabled", "baseAssetId", "quoteAssetId", "translation", "unifiedSymbolId")
    ID_FIELD_NUMBER: _ClassVar[int]
    SYMBOLCATEGORYID_FIELD_NUMBER: _ClassVar[int]
    SORTINGNUMBER_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    TAGS_FIELD_NUMBER: _ClassVar[int]
    FAVORITE_FIELD_NUMBER: _ClassVar[int]
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    BASEASSETID_FIELD_NUMBER: _ClassVar[int]
    QUOTEASSETID_FIELD_NUMBER: _ClassVar[int]
    TRANSLATION_FIELD_NUMBER: _ClassVar[int]
    UNIFIEDSYMBOLID_FIELD_NUMBER: _ClassVar[int]
    id: int
    symbolCategoryId: int
    sortingNumber: float
    name: str
    description: str
    tags: str
    favorite: bool
    enabled: bool
    baseAssetId: int
    quoteAssetId: int
    translation: str
    unifiedSymbolId: int
    def __init__(self, id: _Optional[int] = ..., symbolCategoryId: _Optional[int] = ..., sortingNumber: _Optional[float] = ..., name: _Optional[str] = ..., description: _Optional[str] = ..., tags: _Optional[str] = ..., favorite: bool = ..., enabled: bool = ..., baseAssetId: _Optional[int] = ..., quoteAssetId: _Optional[int] = ..., translation: _Optional[str] = ..., unifiedSymbolId: _Optional[int] = ...) -> None: ...

class ProtoSymbolDescription(_message.Message):
    __slots__ = ("symbolId", "longDescription", "symbolLogo")
    SYMBOLID_FIELD_NUMBER: _ClassVar[int]
    LONGDESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    SYMBOLLOGO_FIELD_NUMBER: _ClassVar[int]
    symbolId: int
    longDescription: str
    symbolLogo: bytes
    def __init__(self, symbolId: _Optional[int] = ..., longDescription: _Optional[str] = ..., symbolLogo: _Optional[bytes] = ...) -> None: ...

class ProtoDynamicLeverage(_message.Message):
    __slots__ = ("leverageId", "name", "description", "tiers", "utcLastUpdateTimestamp")
    LEVERAGEID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    TIERS_FIELD_NUMBER: _ClassVar[int]
    UTCLASTUPDATETIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    leverageId: int
    name: str
    description: str
    tiers: _containers.RepeatedCompositeFieldContainer[ProtoDynamicLeverageTier]
    utcLastUpdateTimestamp: int
    def __init__(self, leverageId: _Optional[int] = ..., name: _Optional[str] = ..., description: _Optional[str] = ..., tiers: _Optional[_Iterable[_Union[ProtoDynamicLeverageTier, _Mapping]]] = ..., utcLastUpdateTimestamp: _Optional[int] = ...) -> None: ...

class ProtoDynamicLeverageTier(_message.Message):
    __slots__ = ("volume", "leverage")
    VOLUME_FIELD_NUMBER: _ClassVar[int]
    LEVERAGE_FIELD_NUMBER: _ClassVar[int]
    volume: int
    leverage: int
    def __init__(self, volume: _Optional[int] = ..., leverage: _Optional[int] = ...) -> None: ...

class ProtoGSLSchedule(_message.Message):
    __slots__ = ("scheduleId", "name", "tiers")
    SCHEDULEID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    TIERS_FIELD_NUMBER: _ClassVar[int]
    scheduleId: int
    name: str
    tiers: _containers.RepeatedCompositeFieldContainer[ProtoGSLScheduleTier]
    def __init__(self, scheduleId: _Optional[int] = ..., name: _Optional[str] = ..., tiers: _Optional[_Iterable[_Union[ProtoGSLScheduleTier, _Mapping]]] = ...) -> None: ...

class ProtoGSLScheduleTier(_message.Message):
    __slots__ = ("startTime", "multiplier")
    STARTTIME_FIELD_NUMBER: _ClassVar[int]
    MULTIPLIER_FIELD_NUMBER: _ClassVar[int]
    startTime: int
    multiplier: int
    def __init__(self, startTime: _Optional[int] = ..., multiplier: _Optional[int] = ...) -> None: ...

class ProtoOrderActionIP(_message.Message):
    __slots__ = ("actionId", "actionIPAddress")
    ACTIONID_FIELD_NUMBER: _ClassVar[int]
    ACTIONIPADDRESS_FIELD_NUMBER: _ClassVar[int]
    actionId: int
    actionIPAddress: str
    def __init__(self, actionId: _Optional[int] = ..., actionIPAddress: _Optional[str] = ...) -> None: ...

class ProtoWithdrawRequest(_message.Message):
    __slots__ = ("id", "traderId", "createTimestamp", "utcLastUpdateTimestamp", "amount", "comment", "requestStatus", "assignedTo", "brokerComment", "moneyDigits")
    ID_FIELD_NUMBER: _ClassVar[int]
    TRADERID_FIELD_NUMBER: _ClassVar[int]
    CREATETIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    UTCLASTUPDATETIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    AMOUNT_FIELD_NUMBER: _ClassVar[int]
    COMMENT_FIELD_NUMBER: _ClassVar[int]
    REQUESTSTATUS_FIELD_NUMBER: _ClassVar[int]
    ASSIGNEDTO_FIELD_NUMBER: _ClassVar[int]
    BROKERCOMMENT_FIELD_NUMBER: _ClassVar[int]
    MONEYDIGITS_FIELD_NUMBER: _ClassVar[int]
    id: int
    traderId: int
    createTimestamp: int
    utcLastUpdateTimestamp: int
    amount: int
    comment: str
    requestStatus: ProtoRequestStatus
    assignedTo: int
    brokerComment: str
    moneyDigits: int
    def __init__(self, id: _Optional[int] = ..., traderId: _Optional[int] = ..., createTimestamp: _Optional[int] = ..., utcLastUpdateTimestamp: _Optional[int] = ..., amount: _Optional[int] = ..., comment: _Optional[str] = ..., requestStatus: _Optional[_Union[ProtoRequestStatus, str]] = ..., assignedTo: _Optional[int] = ..., brokerComment: _Optional[str] = ..., moneyDigits: _Optional[int] = ...) -> None: ...

class ProtoScheduleProfile(_message.Message):
    __slots__ = ("scheduleProfileId", "name", "description", "scheduleTimeZone", "interval", "utcLastUpdateTimestamp")
    SCHEDULEPROFILEID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    SCHEDULETIMEZONE_FIELD_NUMBER: _ClassVar[int]
    INTERVAL_FIELD_NUMBER: _ClassVar[int]
    UTCLASTUPDATETIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    scheduleProfileId: int
    name: str
    description: str
    scheduleTimeZone: str
    interval: _containers.RepeatedCompositeFieldContainer[ProtoInterval]
    utcLastUpdateTimestamp: int
    def __init__(self, scheduleProfileId: _Optional[int] = ..., name: _Optional[str] = ..., description: _Optional[str] = ..., scheduleTimeZone: _Optional[str] = ..., interval: _Optional[_Iterable[_Union[ProtoInterval, _Mapping]]] = ..., utcLastUpdateTimestamp: _Optional[int] = ...) -> None: ...

class ProtoCommissionProfile(_message.Message):
    __slots__ = ("commissionProfileId", "name", "description", "commissionType", "minCommissionType", "minCommissionAssetId", "preciseTradingCommissionRate", "preciseMinCommission", "avoidMinCommissionOnStopOut", "utcLastUpdateTimestamp", "pnlConversionFeeRate")
    COMMISSIONPROFILEID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    COMMISSIONTYPE_FIELD_NUMBER: _ClassVar[int]
    MINCOMMISSIONTYPE_FIELD_NUMBER: _ClassVar[int]
    MINCOMMISSIONASSETID_FIELD_NUMBER: _ClassVar[int]
    PRECISETRADINGCOMMISSIONRATE_FIELD_NUMBER: _ClassVar[int]
    PRECISEMINCOMMISSION_FIELD_NUMBER: _ClassVar[int]
    AVOIDMINCOMMISSIONONSTOPOUT_FIELD_NUMBER: _ClassVar[int]
    UTCLASTUPDATETIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    PNLCONVERSIONFEERATE_FIELD_NUMBER: _ClassVar[int]
    commissionProfileId: int
    name: str
    description: str
    commissionType: ProtoCommissionType
    minCommissionType: ProtoMinCommissionType
    minCommissionAssetId: int
    preciseTradingCommissionRate: int
    preciseMinCommission: int
    avoidMinCommissionOnStopOut: bool
    utcLastUpdateTimestamp: int
    pnlConversionFeeRate: int
    def __init__(self, commissionProfileId: _Optional[int] = ..., name: _Optional[str] = ..., description: _Optional[str] = ..., commissionType: _Optional[_Union[ProtoCommissionType, str]] = ..., minCommissionType: _Optional[_Union[ProtoMinCommissionType, str]] = ..., minCommissionAssetId: _Optional[int] = ..., preciseTradingCommissionRate: _Optional[int] = ..., preciseMinCommission: _Optional[int] = ..., avoidMinCommissionOnStopOut: bool = ..., utcLastUpdateTimestamp: _Optional[int] = ..., pnlConversionFeeRate: _Optional[int] = ...) -> None: ...

class ProtoVolumeProfile(_message.Message):
    __slots__ = ("volumeProfileId", "name", "description", "minVolume", "stepVolume", "maxVolume", "minStake", "stepStake", "maxStake", "maxExposure", "utcLastUpdateTimestamp")
    VOLUMEPROFILEID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    MINVOLUME_FIELD_NUMBER: _ClassVar[int]
    STEPVOLUME_FIELD_NUMBER: _ClassVar[int]
    MAXVOLUME_FIELD_NUMBER: _ClassVar[int]
    MINSTAKE_FIELD_NUMBER: _ClassVar[int]
    STEPSTAKE_FIELD_NUMBER: _ClassVar[int]
    MAXSTAKE_FIELD_NUMBER: _ClassVar[int]
    MAXEXPOSURE_FIELD_NUMBER: _ClassVar[int]
    UTCLASTUPDATETIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    volumeProfileId: int
    name: str
    description: str
    minVolume: int
    stepVolume: int
    maxVolume: int
    minStake: int
    stepStake: int
    maxStake: int
    maxExposure: int
    utcLastUpdateTimestamp: int
    def __init__(self, volumeProfileId: _Optional[int] = ..., name: _Optional[str] = ..., description: _Optional[str] = ..., minVolume: _Optional[int] = ..., stepVolume: _Optional[int] = ..., maxVolume: _Optional[int] = ..., minStake: _Optional[int] = ..., stepStake: _Optional[int] = ..., maxStake: _Optional[int] = ..., maxExposure: _Optional[int] = ..., utcLastUpdateTimestamp: _Optional[int] = ...) -> None: ...

class ProtoExecutionProfile(_message.Message):
    __slots__ = ("executionProfileId", "name", "description", "minBookBDelay", "maxBookBDelay", "executionPolicy", "gslExecutionPolicy", "utcLastUpdateTimestamp", "conditionVolumeUsd")
    EXECUTIONPROFILEID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    MINBOOKBDELAY_FIELD_NUMBER: _ClassVar[int]
    MAXBOOKBDELAY_FIELD_NUMBER: _ClassVar[int]
    EXECUTIONPOLICY_FIELD_NUMBER: _ClassVar[int]
    GSLEXECUTIONPOLICY_FIELD_NUMBER: _ClassVar[int]
    UTCLASTUPDATETIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    CONDITIONVOLUMEUSD_FIELD_NUMBER: _ClassVar[int]
    executionProfileId: int
    name: str
    description: str
    minBookBDelay: int
    maxBookBDelay: int
    executionPolicy: ProtoExecutionPolicy
    gslExecutionPolicy: ProtoGSLExecutionPolicy
    utcLastUpdateTimestamp: int
    conditionVolumeUsd: int
    def __init__(self, executionProfileId: _Optional[int] = ..., name: _Optional[str] = ..., description: _Optional[str] = ..., minBookBDelay: _Optional[int] = ..., maxBookBDelay: _Optional[int] = ..., executionPolicy: _Optional[_Union[ProtoExecutionPolicy, str]] = ..., gslExecutionPolicy: _Optional[_Union[ProtoGSLExecutionPolicy, str]] = ..., utcLastUpdateTimestamp: _Optional[int] = ..., conditionVolumeUsd: _Optional[int] = ...) -> None: ...

class ProtoProtectionProfile(_message.Message):
    __slots__ = ("protectionProfileId", "name", "description", "gslCharge", "slDistance", "tpDistance", "gslDistance", "distanceSetIn", "tolerance")
    PROTECTIONPROFILEID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    GSLCHARGE_FIELD_NUMBER: _ClassVar[int]
    SLDISTANCE_FIELD_NUMBER: _ClassVar[int]
    TPDISTANCE_FIELD_NUMBER: _ClassVar[int]
    GSLDISTANCE_FIELD_NUMBER: _ClassVar[int]
    DISTANCESETIN_FIELD_NUMBER: _ClassVar[int]
    TOLERANCE_FIELD_NUMBER: _ClassVar[int]
    protectionProfileId: int
    name: str
    description: str
    gslCharge: int
    slDistance: int
    tpDistance: int
    gslDistance: int
    distanceSetIn: ProtoSymbolDistanceType
    tolerance: int
    def __init__(self, protectionProfileId: _Optional[int] = ..., name: _Optional[str] = ..., description: _Optional[str] = ..., gslCharge: _Optional[int] = ..., slDistance: _Optional[int] = ..., tpDistance: _Optional[int] = ..., gslDistance: _Optional[int] = ..., distanceSetIn: _Optional[_Union[ProtoSymbolDistanceType, str]] = ..., tolerance: _Optional[int] = ...) -> None: ...

class ProtoSwapFreeProfile(_message.Message):
    __slots__ = ("swapFreeProfileId", "name", "description", "rolloverCommission", "skipRolloverDays", "rolloverChargePeriod", "rolloverCommission3Days", "utcLastUpdateTimestamp")
    SWAPFREEPROFILEID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    ROLLOVERCOMMISSION_FIELD_NUMBER: _ClassVar[int]
    SKIPROLLOVERDAYS_FIELD_NUMBER: _ClassVar[int]
    ROLLOVERCHARGEPERIOD_FIELD_NUMBER: _ClassVar[int]
    ROLLOVERCOMMISSION3DAYS_FIELD_NUMBER: _ClassVar[int]
    UTCLASTUPDATETIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    swapFreeProfileId: int
    name: str
    description: str
    rolloverCommission: int
    skipRolloverDays: int
    rolloverChargePeriod: int
    rolloverCommission3Days: ProtoDayOfWeek
    utcLastUpdateTimestamp: int
    def __init__(self, swapFreeProfileId: _Optional[int] = ..., name: _Optional[str] = ..., description: _Optional[str] = ..., rolloverCommission: _Optional[int] = ..., skipRolloverDays: _Optional[int] = ..., rolloverChargePeriod: _Optional[int] = ..., rolloverCommission3Days: _Optional[_Union[ProtoDayOfWeek, str]] = ..., utcLastUpdateTimestamp: _Optional[int] = ...) -> None: ...

class ProtoHoliday(_message.Message):
    __slots__ = ("holidayId", "name", "description", "scheduleTimeZone", "holidayDate", "isRecurring", "startSecond", "endSecond")
    HOLIDAYID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    SCHEDULETIMEZONE_FIELD_NUMBER: _ClassVar[int]
    HOLIDAYDATE_FIELD_NUMBER: _ClassVar[int]
    ISRECURRING_FIELD_NUMBER: _ClassVar[int]
    STARTSECOND_FIELD_NUMBER: _ClassVar[int]
    ENDSECOND_FIELD_NUMBER: _ClassVar[int]
    holidayId: int
    name: str
    description: str
    scheduleTimeZone: str
    holidayDate: int
    isRecurring: bool
    startSecond: int
    endSecond: int
    def __init__(self, holidayId: _Optional[int] = ..., name: _Optional[str] = ..., description: _Optional[str] = ..., scheduleTimeZone: _Optional[str] = ..., holidayDate: _Optional[int] = ..., isRecurring: bool = ..., startSecond: _Optional[int] = ..., endSecond: _Optional[int] = ...) -> None: ...

class ProtoHolidayProfile(_message.Message):
    __slots__ = ("holidayProfileId", "name", "description", "holidayId", "utcLastUpdateTimestamp")
    HOLIDAYPROFILEID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    HOLIDAYID_FIELD_NUMBER: _ClassVar[int]
    UTCLASTUPDATETIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    holidayProfileId: int
    name: str
    description: str
    holidayId: _containers.RepeatedScalarFieldContainer[int]
    utcLastUpdateTimestamp: int
    def __init__(self, holidayProfileId: _Optional[int] = ..., name: _Optional[str] = ..., description: _Optional[str] = ..., holidayId: _Optional[_Iterable[int]] = ..., utcLastUpdateTimestamp: _Optional[int] = ...) -> None: ...

class ProtoSwapAndDividendSymbol(_message.Message):
    __slots__ = ("symbolId", "swapRollover3Days", "swapLong", "swapShort", "swapCalculationType", "dividendsLong", "dividendsShort", "dividendTime", "swapTime", "swapPeriod")
    SYMBOLID_FIELD_NUMBER: _ClassVar[int]
    SWAPROLLOVER3DAYS_FIELD_NUMBER: _ClassVar[int]
    SWAPLONG_FIELD_NUMBER: _ClassVar[int]
    SWAPSHORT_FIELD_NUMBER: _ClassVar[int]
    SWAPCALCULATIONTYPE_FIELD_NUMBER: _ClassVar[int]
    DIVIDENDSLONG_FIELD_NUMBER: _ClassVar[int]
    DIVIDENDSSHORT_FIELD_NUMBER: _ClassVar[int]
    DIVIDENDTIME_FIELD_NUMBER: _ClassVar[int]
    SWAPTIME_FIELD_NUMBER: _ClassVar[int]
    SWAPPERIOD_FIELD_NUMBER: _ClassVar[int]
    symbolId: int
    swapRollover3Days: ProtoDayOfWeek
    swapLong: float
    swapShort: float
    swapCalculationType: ProtoSwapCalculationType
    dividendsLong: int
    dividendsShort: int
    dividendTime: int
    swapTime: int
    swapPeriod: int
    def __init__(self, symbolId: _Optional[int] = ..., swapRollover3Days: _Optional[_Union[ProtoDayOfWeek, str]] = ..., swapLong: _Optional[float] = ..., swapShort: _Optional[float] = ..., swapCalculationType: _Optional[_Union[ProtoSwapCalculationType, str]] = ..., dividendsLong: _Optional[int] = ..., dividendsShort: _Optional[int] = ..., dividendTime: _Optional[int] = ..., swapTime: _Optional[int] = ..., swapPeriod: _Optional[int] = ...) -> None: ...

class ProtoSwapAndDividendProfile(_message.Message):
    __slots__ = ("swapAndDividendProfileId", "name", "description", "utcLastUpdateTimestamp", "symbol")
    SWAPANDDIVIDENDPROFILEID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    UTCLASTUPDATETIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    SYMBOL_FIELD_NUMBER: _ClassVar[int]
    swapAndDividendProfileId: int
    name: str
    description: str
    utcLastUpdateTimestamp: int
    symbol: _containers.RepeatedCompositeFieldContainer[ProtoSwapAndDividendSymbol]
    def __init__(self, swapAndDividendProfileId: _Optional[int] = ..., name: _Optional[str] = ..., description: _Optional[str] = ..., utcLastUpdateTimestamp: _Optional[int] = ..., symbol: _Optional[_Iterable[_Union[ProtoSwapAndDividendSymbol, _Mapping]]] = ...) -> None: ...

class ProtoLightSwapAndDividendProfile(_message.Message):
    __slots__ = ("swapAndDividendProfileId", "name", "description")
    SWAPANDDIVIDENDPROFILEID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    swapAndDividendProfileId: int
    name: str
    description: str
    def __init__(self, swapAndDividendProfileId: _Optional[int] = ..., name: _Optional[str] = ..., description: _Optional[str] = ...) -> None: ...

class ProtoFuturesSettings(_message.Message):
    __slots__ = ("datesTimeZone", "lastTradeTimestampInMinutes", "expirationTimestampInMinutes")
    DATESTIMEZONE_FIELD_NUMBER: _ClassVar[int]
    LASTTRADETIMESTAMPINMINUTES_FIELD_NUMBER: _ClassVar[int]
    EXPIRATIONTIMESTAMPINMINUTES_FIELD_NUMBER: _ClassVar[int]
    datesTimeZone: str
    lastTradeTimestampInMinutes: int
    expirationTimestampInMinutes: int
    def __init__(self, datesTimeZone: _Optional[str] = ..., lastTradeTimestampInMinutes: _Optional[int] = ..., expirationTimestampInMinutes: _Optional[int] = ...) -> None: ...

class ProtoIbCommissionSymbolCategory(_message.Message):
    __slots__ = ("symbolCategoryId", "introducingBrokerCommissionRate", "pocketCommissionRate", "pocketMarkupRate", "ibCommissionsType")
    SYMBOLCATEGORYID_FIELD_NUMBER: _ClassVar[int]
    INTRODUCINGBROKERCOMMISSIONRATE_FIELD_NUMBER: _ClassVar[int]
    POCKETCOMMISSIONRATE_FIELD_NUMBER: _ClassVar[int]
    POCKETMARKUPRATE_FIELD_NUMBER: _ClassVar[int]
    IBCOMMISSIONSTYPE_FIELD_NUMBER: _ClassVar[int]
    symbolCategoryId: int
    introducingBrokerCommissionRate: int
    pocketCommissionRate: int
    pocketMarkupRate: int
    ibCommissionsType: ProtoCommissionType
    def __init__(self, symbolCategoryId: _Optional[int] = ..., introducingBrokerCommissionRate: _Optional[int] = ..., pocketCommissionRate: _Optional[int] = ..., pocketMarkupRate: _Optional[int] = ..., ibCommissionsType: _Optional[_Union[ProtoCommissionType, str]] = ...) -> None: ...

class ProtoTradeNotificationProfile(_message.Message):
    __slots__ = ("tradeNotificationProfileId", "name", "description", "bookType", "notifyAtCbroker", "notifyAtEmail", "usdVolumeCbroker", "usdVolumeEmail", "utcLastUpdateTimestamp", "emails")
    TRADENOTIFICATIONPROFILEID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    BOOKTYPE_FIELD_NUMBER: _ClassVar[int]
    NOTIFYATCBROKER_FIELD_NUMBER: _ClassVar[int]
    NOTIFYATEMAIL_FIELD_NUMBER: _ClassVar[int]
    USDVOLUMECBROKER_FIELD_NUMBER: _ClassVar[int]
    USDVOLUMEEMAIL_FIELD_NUMBER: _ClassVar[int]
    UTCLASTUPDATETIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    EMAILS_FIELD_NUMBER: _ClassVar[int]
    tradeNotificationProfileId: int
    name: str
    description: str
    bookType: ProtoBookRequestType
    notifyAtCbroker: bool
    notifyAtEmail: bool
    usdVolumeCbroker: int
    usdVolumeEmail: int
    utcLastUpdateTimestamp: int
    emails: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, tradeNotificationProfileId: _Optional[int] = ..., name: _Optional[str] = ..., description: _Optional[str] = ..., bookType: _Optional[_Union[ProtoBookRequestType, str]] = ..., notifyAtCbroker: bool = ..., notifyAtEmail: bool = ..., usdVolumeCbroker: _Optional[int] = ..., usdVolumeEmail: _Optional[int] = ..., utcLastUpdateTimestamp: _Optional[int] = ..., emails: _Optional[_Iterable[str]] = ...) -> None: ...

class ProtoManagerLightTrader(_message.Message):
    __slots__ = ("traderId", "login", "groupId", "depositAssetId", "name", "lastName", "registrationTimestamp", "subAccountOf", "brokerName", "strategyProviderName", "strategyProviderId")
    TRADERID_FIELD_NUMBER: _ClassVar[int]
    LOGIN_FIELD_NUMBER: _ClassVar[int]
    GROUPID_FIELD_NUMBER: _ClassVar[int]
    DEPOSITASSETID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    LASTNAME_FIELD_NUMBER: _ClassVar[int]
    REGISTRATIONTIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    SUBACCOUNTOF_FIELD_NUMBER: _ClassVar[int]
    BROKERNAME_FIELD_NUMBER: _ClassVar[int]
    STRATEGYPROVIDERNAME_FIELD_NUMBER: _ClassVar[int]
    STRATEGYPROVIDERID_FIELD_NUMBER: _ClassVar[int]
    traderId: int
    login: int
    groupId: int
    depositAssetId: int
    name: str
    lastName: str
    registrationTimestamp: int
    subAccountOf: int
    brokerName: str
    strategyProviderName: str
    strategyProviderId: int
    def __init__(self, traderId: _Optional[int] = ..., login: _Optional[int] = ..., groupId: _Optional[int] = ..., depositAssetId: _Optional[int] = ..., name: _Optional[str] = ..., lastName: _Optional[str] = ..., registrationTimestamp: _Optional[int] = ..., subAccountOf: _Optional[int] = ..., brokerName: _Optional[str] = ..., strategyProviderName: _Optional[str] = ..., strategyProviderId: _Optional[int] = ...) -> None: ...

class ProtoInsertTrendbar(_message.Message):
    __slots__ = ("timestamp", "open", "high", "low", "close", "volume", "trendbarId")
    TIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    OPEN_FIELD_NUMBER: _ClassVar[int]
    HIGH_FIELD_NUMBER: _ClassVar[int]
    LOW_FIELD_NUMBER: _ClassVar[int]
    CLOSE_FIELD_NUMBER: _ClassVar[int]
    VOLUME_FIELD_NUMBER: _ClassVar[int]
    TRENDBARID_FIELD_NUMBER: _ClassVar[int]
    timestamp: int
    open: float
    high: float
    low: float
    close: float
    volume: int
    trendbarId: int
    def __init__(self, timestamp: _Optional[int] = ..., open: _Optional[float] = ..., high: _Optional[float] = ..., low: _Optional[float] = ..., close: _Optional[float] = ..., volume: _Optional[int] = ..., trendbarId: _Optional[int] = ...) -> None: ...

class ProtoInsertTrendbarError(_message.Message):
    __slots__ = ("trendbarId", "errorDescription")
    TRENDBARID_FIELD_NUMBER: _ClassVar[int]
    ERRORDESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    trendbarId: int
    errorDescription: str
    def __init__(self, trendbarId: _Optional[int] = ..., errorDescription: _Optional[str] = ...) -> None: ...
