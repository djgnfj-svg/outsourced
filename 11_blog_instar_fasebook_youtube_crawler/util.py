import time
import random

def _custom_sleep(min=1, max=3):
    time.sleep(random.uniform(min, max))
