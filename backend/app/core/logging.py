# Temporary stub. We'll fill this in fully in Step 15.
# For now it just needs to exist so main.py can import it.
import structlog

def configure_logging():
    """
    Configures structlog for structured JSON logging.
    Called once at application startup in main.py's lifespan function.
    Structured logging means every log line is a JSON object with
    consistent fields: timestamp, level, event, and any extra context.
    This makes logs searchable and parseable by tools like Grafana Loki.
    """
    structlog.configure(
        processors=[
            structlog.stdlib.add_log_level,
            structlog.stdlib.PositionalArgumentsFormatter(),
            structlog.processors.TimeStamper(fmt="iso"),
            structlog.processors.JSONRenderer(),
        ],
    )