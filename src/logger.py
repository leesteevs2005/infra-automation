import logging
import os

def setup_logger(log_file='logs/automation.log', level=logging.INFO):
    """Configura o sistema de logging para o projeto."""
    log_dir = os.path.dirname(log_file)
    if log_dir and not os.path.exists(log_file):
        if log_dir:
            os.makedirs(log_dir, exist_ok=True)

    logging.basicConfig(
        level=level,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(log_file),
            logging.StreamHandler()
        ]
    )
    return logging.getLogger("InfraAutomation")
