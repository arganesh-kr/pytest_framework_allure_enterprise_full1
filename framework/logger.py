import logging, json
from datetime import datetime
def get_logger(name='framework'):
    logger = logging.getLogger(name)
    if not logger.handlers:
        handler = logging.StreamHandler()
        formatter = logging.Formatter('%(message)s')
        handler.setFormatter(formatter)
        logger.addHandler(handler)
        logger.setLevel(logging.INFO)
    return logger

def log_json(logger, level, message, **kwargs):
    record = {'time': datetime.utcnow().isoformat(), 'level': level, 'msg': message, **kwargs}
    logger.log(level, json.dumps(record))
