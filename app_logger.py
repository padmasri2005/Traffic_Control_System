import logging
import os
from config import Log_DIR, Log_FILE

os.makedirs(Log_DIR,exist_ok=True)

logging.basicConfig(
    filename=os.path.join(Log_DIR,Log_FILE),
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | Line:%(lineno)d | %(message)s"
)

logger = logging.getLogger(__name__)