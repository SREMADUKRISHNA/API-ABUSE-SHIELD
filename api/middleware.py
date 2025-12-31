import time
from fastapi import Request
from storage.database import SessionLocal
from collector.traffic_logger import TrafficLogger
from analyzer.behavior_profile import BehaviorProfiler
from analyzer.anomaly_detector import AnomalyDetector

async def log_requests_middleware(request: Request, call_next):
    start_time = time.time()
    
    # Process request
    response = await call_next(request)
    
    process_time = time.time() - start_time
    
    # Extract info
    # In a real app, token might be in header "Authorization"
    # For simulation, we check query param or header
    token = request.headers.get("X-API-Token") or request.query_params.get("token") or "ANONYMOUS"
    
    # Don't log favicon or static assets to keep DB clean for demo
    if request.url.path.startswith("/static") or request.url.path == "/favicon.ico":
        return response

    # Async logging to DB
    db = SessionLocal()
    try:
        logger = TrafficLogger(db)
        log_data = {
            "path": request.url.path,
            "method": request.method,
            "token": token,
            "ip": request.client.host,
            "status_code": response.status_code,
            "duration": process_time
        }
        logger.log_request(log_data)
        
        # Trigger real-time analysis
        profiler = BehaviorProfiler(db)
        profiler.update_profile(token)
        
        detector = AnomalyDetector(db)
        detector.check_token(token)
        
    except Exception as e:
        print(f"VSMK Logging Error: {e}")
    finally:
        db.close()
        
    return response
