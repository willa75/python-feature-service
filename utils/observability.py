from aws_lambda_powertools import Metrics, Tracer
from aws_lambda_powertools.logging import Logger

logger = Logger()
tracer = Tracer()
metrics = Metrics()