import threading
import time

weeping_run = threading.Event()


def oscillator_odd(motor):
    while True:
        weeping_run.wait()
        motor[0].setVelocity(0.5)
        motor[0].setPosition(-0.5)
        time.sleep(1)
        motor[0].setPosition(0.5)
        time.sleep(1)


def oscillator_even(motor):
    while True:
        weeping_run.wait()
        motor[0].setVelocity(0.5)
        motor[0].setPosition(0.5)
        time.sleep(1)
        motor[0].setPosition(-0.5)
        time.sleep(1)


def activate_weep(a_dict):
    for an_int, motor in a_dict.items():
        mover = oscillator_even if an_int % 2 == 0 else oscillator_odd
        threading.Thread(target=mover, args=(motor,), daemon=True).start()
