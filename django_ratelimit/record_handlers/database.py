from logging import getLogger

from django.db import IntegrityError
from django.db.models import F
from django_ratelimit.models import ExceededLimitRecord
from django_ratelimit.record_handlers.base import AbstractRateLimitRecordHandler
from django_ratelimit.record_handlers.helpers import (
    get_client_ip_address,
    get_client_path_info,
    get_client_user_agent,
    get_client_username,
)

log = getLogger(__name__)


class DatabaseRecordHandler(AbstractRateLimitRecordHandler):
    """
    Handler implementation for limit exceeded records in database.
    """

    def exceeded_limit_record(self, request) -> None:
        """
        When rate limit for api is exceeded, save attempt record in database,
        and if it already exists update access attempt failures.
        """
        if request is None:
            log.error(
                "DRL: DatabaseRecordHandler.exceeded_limit_record does not function without a request."
            )
            return
        
        client_ip_address = get_client_ip_address(request)
        username = get_client_username(request)
        path_info = get_client_path_info(request)
        user_agent = get_client_user_agent(request)

        updated_rows = ExceededLimitRecord.objects.filter(
            user_agent=user_agent,
            ip_address=client_ip_address,
            username=username,
            path_info=path_info,
        ).update(access_attempt_failures=F("access_attempt_failures") + 1)
        
        if updated_rows > 0:
            # Record existed and was successfully incremented
            return
            
        # Record doesn't exist, create it (only happens on first violation)
        try:
            ExceededLimitRecord.objects.create(
                user_agent=user_agent,
                ip_address=client_ip_address,
                username=username,
                path_info=path_info,
                access_attempt_failures=1
            )
        except IntegrityError:
            # Race condition: another process created the record between
            # our update attempt and create attempt. Just increment it.
            ExceededLimitRecord.objects.filter(
                user_agent=user_agent,
                ip_address=client_ip_address,
                username=username,
                path_info=path_info,
            ).update(access_attempt_failures=F("access_attempt_failures") + 1)
