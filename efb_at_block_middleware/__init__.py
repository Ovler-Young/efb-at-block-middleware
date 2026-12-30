# coding: utf-8
import logging
from typing import Optional, override

from ehforwarderbot import Middleware, Message
from ehforwarderbot.types import InstanceID, ModuleID

from .__version__ import __version__ as version


class AtBlockMiddleware(Middleware):
    """
    EFB Middleware - Strip @all substitutions from QQ Group Manager (2854196310)
    """

    middleware_id: ModuleID = ModuleID("at_block.AtBlockMiddleware")
    middleware_name: str = "At Block Middleware"
    __version__: str = version

    BLOCKED_UID = "2854196310"

    logger: logging.Logger = logging.getLogger("plugins.%s" % middleware_id)

    def __init__(self, instance_id: Optional[InstanceID] = None) -> None:
        super().__init__(instance_id)

    @override
    def process_message(self, message: Message) -> Optional[Message]:
        if not message.substitutions:
            return message
        if not message.author or message.author.uid != self.BLOCKED_UID:
            return message

        self.logger.debug("Stripping substitutions from message by %s", self.BLOCKED_UID)
        message.substitutions = None
        return message
