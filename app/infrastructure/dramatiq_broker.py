import dramatiq
from dramatiq.brokers.redis import RedisBroker
from app.infrastructure.config import settings

# Configure Dramatiq to use Redis
redis_broker = RedisBroker(url=settings.REDIS_URL)
dramatiq.set_broker(redis_broker)
