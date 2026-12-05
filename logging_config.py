
import logging
from pathlib import Path


def configure_logging():
    """Configura o registro de eventos da aplicação."""

    log_directory = Path(__file__).resolve().parent / "logs"
    log_directory.mkdir(exist_ok=True)

    log_file = log_directory / "app.log"

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        handlers=[
            logging.FileHandler(log_file, encoding="utf-8"),
            logging.StreamHandler()
        ]
    )
