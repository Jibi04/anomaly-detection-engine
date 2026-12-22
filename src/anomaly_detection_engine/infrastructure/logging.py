import logging
import logging.config

def setup_logging(level='INFO'):
    logging.config.dictConfig({
        "disable_existing_loggers": False,
        "version": 1.0,

        "formatters": {
            "standard": {
                "format": "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
            }
        },

        "handlers": {
            "console": {
                "level": level,
                "class": "logging.StreamHandler",
                "formatter": "standard"
            }
        },

        "root": {
            "handlers": ["console"],
            "level": level
        }
    })