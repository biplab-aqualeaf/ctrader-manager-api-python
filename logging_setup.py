import logging.config
import json

from google.protobuf.message import Message
from google.protobuf.json_format import MessageToDict


def setup_logging() -> None:
    config = {
        'version': 1,
        'disable_existing_loggers': False,
        'formatters': {
            'standard': {
                'format': '%(asctime)s %(levelname)s [%(name)s] %(message)s'
            },
        },
        'handlers': {
            'stdout': {
                'formatter': 'standard',
                'class': 'logging.StreamHandler',
                'stream': 'ext://sys.stdout',
            },
        },
        'loggers': {
            'root': {
                'handlers': ['stdout'],
                'level': 'DEBUG',
            },
        }
    }

    logging.config.dictConfig(config=config)


def log_protobuf_message(message: Message) -> str:
    """
    Format a protobuf message into a JSON-like single-line string for logging.

    Args:
        message: The protobuf message instance to log.

    Returns:
        A single-line JSON-like string representing the protobuf message.
    """
    # Get the class name of the message
    class_name = message.DESCRIPTOR.name

    # Convert the protobuf message to a dictionary
    try:
        message_dict = MessageToDict(message, including_default_value_fields=False)
    except TypeError:
        message_dict = MessageToDict(message)

    # Serialize the dictionary to a JSON-like string
    serialized_message = json.dumps(message_dict, separators=(',', ': '))

    # Format the message with the class name
    return f"{class_name}: {serialized_message}"
