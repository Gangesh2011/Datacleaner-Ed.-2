import logging
logger = logging.getLogger("datacleaner_module")
logger.setLevel(logging.DEBUG)

console = logging.StreamHandler()                  # FOR CONSOLE
console.setLevel(logging.WARNING)

devolper = logging.FileHandler("developer.log")        # FOR DEBUGGING
devolper.setLevel(logging.DEBUG)


formatter = logging.Formatter(
    "%(asctime)s | %(filename)s | %(levelname)s \n%(message)s\n",
    datefmt="%Y-%m-%d %H:%M:%S",
)
dev_formatter = logging.Formatter(
    "%(asctime)s | %(filename)s | %(levelname)s | %(funcName)s:%(lineno)d | --> \n%(message)s\nRadhe Krishna",
    datefmt="%Y-%m-%d %H:%M:%S",
)
console.setFormatter(formatter)
devolper.setFormatter(dev_formatter)

logger.addHandler(console)
logger.addHandler(devolper)

