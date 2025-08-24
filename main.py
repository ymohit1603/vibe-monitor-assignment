"""
Simple FastAPI service with observability (metrics, logs, traces)
This demonstrates basic monitoring setup for microservices
"""

import logging
import json
from datetime import datetime
from fastapi import FastAPI
from prometheus_fastapi_instrumentator import Instrumentator
from opentelemetry import trace
from opentelemetry.exporter.otlp.proto.grpc.trace_exporter import OTLPSpanExporter
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor
from opentelemetry.instrumentation.fastapi import FastAPIInstrumentor
import uvicorn

# Configure structured JSON logging
class JSONFormatter(logging.Formatter):
    """Custom formatter to output logs in JSON format"""
    def format(self, record):
        log_entry = {
            "timestamp": datetime.utcnow().isoformat() + "Z",
            "level": record.levelname,
            "message": record.getMessage(),
            "service": "fastapi-demo",
        }
        return json.dumps(log_entry)

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("fastapi-demo")
handler = logging.StreamHandler()
handler.setFormatter(JSONFormatter())
logger.handlers = [handler]

# Setup OpenTelemetry tracing
trace.set_tracer_provider(TracerProvider())
tracer = trace.get_tracer(__name__)

# Configure OTLP exporter (sends traces to Tempo via docker-compose)
otlp_exporter = OTLPSpanExporter(
    endpoint="http://tempo:4317",  # Tempo service in docker-compose
    insecure=True  # For local development
)

# Add the span processor to export traces
span_processor = BatchSpanProcessor(otlp_exporter)
trace.get_tracer_provider().add_span_processor(span_processor)

# Create FastAPI app
app = FastAPI(
    title="Simple FastAPI with Observability",
    description="Demo service showing metrics, logs, and traces",
    version="1.0.0"
)

# Setup Prometheus metrics (automatically instruments FastAPI)
instrumentator = Instrumentator()
instrumentator.instrument(app)
instrumentator.expose(app)  # Exposes metrics at /metrics endpoint

# Instrument FastAPI with OpenTelemetry (automatic tracing)
FastAPIInstrumentor.instrument_app(app)

@app.get("/ping")
async def ping():
    """
    Simple health check endpoint
    Demonstrates automatic metrics collection and tracing
    """
    # Create a custom span for demonstration
    with tracer.start_as_current_span("ping_operation") as span:
        span.set_attribute("endpoint", "/ping")
        
        # Log the request (will be collected by Loki)
        logger.info("Ping endpoint called")
        
        return {"msg": "pong", "timestamp": datetime.utcnow().isoformat()}

@app.get("/")
async def root():
    """Root endpoint for basic service info"""
    logger.info("Root endpoint called")
    return {
        "service": "fastapi-observability-demo",
        "endpoints": {
            "/ping": "Health check",
            "/metrics": "Prometheus metrics",
            "/docs": "API documentation"
        }
    }

if __name__ == "__main__":
    logger.info("Starting FastAPI service with observability")
    uvicorn.run(app, host="0.0.0.0", port=8000)
