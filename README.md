# FastAPI Observability Demo

A simple FastAPI service demonstrating the **three pillars of observability**:
- **Metrics** (Prometheus + Grafana)
- **Logs** (Loki + Promtail + Grafana)  
- **Traces** (Tempo + OpenTelemetry + Grafana)

## 🏗️ Architecture Overview

```
FastAPI App (port 8000)
    ├── Metrics → Prometheus (port 9090)
    ├── Logs → Promtail → Loki (port 3100)
    └── Traces → Tempo (port 3200)
                    ↓
            Grafana (port 3000) - Visualizes everything
```

## 🚀 Quick Start

1. **Build and start all services:**
   ```bash
   docker-compose up --build
   ```

2. **Generate sample traffic:**
   ```bash
   pip install requests
   python simulate_traffic.py
   ```

3. **Access the services:**
   - FastAPI App: http://localhost:8000
   - FastAPI Docs: http://localhost:8000/docs
   - Prometheus: http://localhost:9090
   - Grafana: http://localhost:3000 (admin/admin)

## 📊 What You'll See

### Metrics (Prometheus)
- HTTP request counts by endpoint
- Response time percentiles
- Error rates and status codes
- Automatically exposed at `/metrics`

### Logs (Loki)
- Structured JSON logs from FastAPI
- Container logs from all services
- Searchable by service, level, message

### Traces (Tempo)  
- Distributed tracing spans
- Request flow visualization
- Performance bottleneck identification

## 📁 File Structure

```
├── main.py                    # FastAPI app with observability
├── requirements.txt           # Python dependencies
├── Dockerfile                 # Container for FastAPI app
├── docker-compose.yml         # All services orchestration
├── prometheus.yml             # Prometheus scraping config
├── tempo.yaml                 # Tempo tracing config
├── promtail-config.yml        # Log collection config
├── grafana-provisioning/      # Auto-configure Grafana datasources
└── simulate_traffic.py        # Generate test traffic
```

## 🔧 Key Components Explained

**FastAPI App (`main.py`)**:
- Prometheus metrics via `prometheus_fastapi_instrumentator`
- Structured JSON logging
- OpenTelemetry tracing with OTLP exporter

**Infrastructure (`docker-compose.yml`)**:
- Multi-container setup with proper networking
- Pre-configured datasource connections
- Persistent volume mounts for configs

## 🎯 Interview Talking Points

1. **Three Pillars**: Metrics (what), Logs (why), Traces (where)
2. **Auto-instrumentation**: Minimal code changes for maximum observability
3. **Correlation**: Single request visible across all three pillars
4. **Production-ready**: OTLP standard, industry-standard tools
5. **Scalability**: All components horizontally scalable

## 🛑 Troubleshooting

**Connection errors?** Wait 30-60 seconds for all services to start.

**No metrics?** Check if Prometheus is scraping: http://localhost:9090/targets

**No traces?** Verify FastAPI app can reach Tempo container on port 4317.
