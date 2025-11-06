from logy import logging
def sub(a,b):
    logging.debug("Subtraction operation is taking place")
    return (a-b)


logging.debug("The Subtraction function is called")
sub(10,15)