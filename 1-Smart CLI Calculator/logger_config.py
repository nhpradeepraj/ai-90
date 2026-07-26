import logging
logging.basicConfig(
    filename="logs/app.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(filename)s | %(funcName)s | %(message)s",
    filemode='a'
)