import logging

logging.basicConfig(
    filename="pop.log",
    filemode='w',
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

logger = logging.getLogger("Arithmatic")

def add(a,b):
    res = a+b
    logger.debug(f"adding {a} and {b} is {res}")
    return res

def mul(a,b):
    res = a*b
    logger.debug(f"multiply {a} and {b} is {res}")
    return res
def div(a,b):
    try:
        res = a/b
        logger.debug(f"dividing {a} and {b} is {res}")
        return res
    except(ZeroDivisionError):
        logger.error("Try again !!!")
        return None

add(3,4)
mul(6,9)
div(3,9)

