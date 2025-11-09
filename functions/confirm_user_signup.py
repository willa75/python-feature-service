import os
import boto3
from datetime import datetime, timezone

from aws_lambda_powertools.utilities.typing.lambda_context import LambdaContext
from aws_lambda_powertools.metrics import MetricUnit
from aws_lambda_powertools.utilities.parser import parse
from ulid import ULID

from utils.observability import tracer, logger, metrics
from internal_types.aws_events import PostConfirmationEvent, UserPoolTriggerSourceEnum

dynamodb = boto3.resource('dynamodb')
USERS_TABLE = os.environ['USERS_TABLE']
table = dynamodb.Table(USERS_TABLE)

@tracer.capture_lambda_handler
@logger.inject_lambda_context()
@metrics.log_metrics
def handler(event: dict, context: LambdaContext):
    logger.info("The post confirmation event before validation", event)
    parsed_event = parse(event=event, model=PostConfirmationEvent)
    if( parsed_event.triggerSource == UserPoolTriggerSourceEnum.confirmUser ):
        user_name = parsed_event.userName # cognitoId
        email = parsed_event.request.email
        name = parsed_event.request.name

        id = ULID()
        current_datetime = datetime.now(timezone.utc)
        iso_format = current_datetime.isoformat()
        user = {
            'id': id,
            'name': name,
            'email': email,
            'cognito_id': user_name,
            'created_at': iso_format,
            'updated_at': iso_format
        }

        logger("attempting to save user info", user, table=USERS_TABLE)
        table.put_item(Item=user)
        metrics.add_metric(name="userCreated", unit=MetricUnit.Count, value=1)


    return event