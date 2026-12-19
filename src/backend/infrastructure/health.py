"""Health check endpoint (NFR-07)"""
from datetime import datetime


class HealthChecker:
    """Health check service with startup tracking"""

    def __init__(self):
        self.startup_time = None
        self.is_healthy = False

    def startup(self):
        """Mark service as started"""
        self.startup_time = datetime.utcnow()
        self.is_healthy = True

    def get_health_status(self) -> dict:
        """Get health status (NFR-07: returns within 1 second)

        Returns:
            {
                "status": "healthy",
                "timestamp": ISO8601,
                "uptime_seconds": integer,
                "startup_time": ISO8601
            }
        """
        if not self.is_healthy:
            return {
                "status": "unhealthy",
                "timestamp": datetime.utcnow().isoformat(),
                "reason": "Service not started",
            }

        uptime_seconds = (
            datetime.utcnow() - self.startup_time
        ).total_seconds()

        return {
            "status": "healthy",
            "timestamp": datetime.utcnow().isoformat(),
            "uptime_seconds": int(uptime_seconds),
            "startup_time": self.startup_time.isoformat(),
        }

    def is_ready(self) -> bool:
        """Check if service is ready (NFR-07)"""
        return self.is_healthy


# Global health checker instance
health_checker = HealthChecker()
