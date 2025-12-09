import inspect
import logging


class Logging_Class:
    @staticmethod
    def log_genarator():
        name = inspect.stack()[1][3]
        logger = logging.getLogger(name)
        logfile = logging.FileHandler("C:\\Users\ASUS\\upload_677d3d29-c184-4e95-8fe5-9ea405142aa9\Pytest_Credkart - Copy - Copy\\Logs\\CredKart_Logfile.log")
        format = logging.Formatter("%(asctime)s - %(levelname)s - %(name)s - %(funcName)s - %(message)s")
        logfile.setFormatter(format)
        logger.addHandler(logfile)
        logger.setLevel(logging.INFO)
        return logger


# File
# Format
# file-->format
# add log
# log level

# Debug
# Info
# warning
# error
# critical
