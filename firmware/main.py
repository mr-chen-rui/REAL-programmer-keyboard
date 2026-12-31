from gpiozero import Button
from gpiozero import DigitalOutputDevice
import time
import threading

row_1 = DigitalOutputDevice(21, initial_value=True)
row_2 = DigitalOutputDevice(26, initial_value=True)

col_1 = DigitalOutputDevice(19)
col_2 = DigitalOutputDevice(13)
col_3 = DigitalOutputDevice(6)
col_4 = DigitalOutputDevice(5)

zero_button = Button(17, pull_up=True, bounce_time=0.05)
one_button = Button(17, pull_up=True, bounce_time=0.05)
del_button = Button(17, pull_up=True, bounce_time=0.05)

input_buffer = []

def pressed_zero():
    input_buffer.append(0)
    flush_buffer()

def pressed_one():
    input_buffer.append(1)
    flush_buffer()

def pressed_del():
    if len(input_buffer) > 0:
        input_buffer.pop()
    else:
        report = bytes([0x00, 0x00, 0x7f, 0x00, 0x00, 0x00, 0x00])
        ## send delete code if there is nothing in the buffer
        send_report(report)

zero_button.when_pressed = pressed_zero
one_button.when_pressed = pressed_one
del_button.when_pressed = pressed_del

def flush_buffer():
    global input_buffer
    if len(input_buffer) == 8:
        keycode = ""
        for i in input_buffer:
            keycode += str(i)
        input_buffer = []
        keycode = int(keycode, 2)
        keycode = bytes([0x00, 0x00, keycode, 0x00, 0x00, 0x00, 0x00]) 
        ## HID keyboard reports are in the format [Modifier (e.g. ctrl, alt), Reserved, Key1,...,Key6].
        ## Mine will only send one key at a time
        send_report(keycode)

def send_report(report):
    with open('dev/hidg0', 'rb+') as output:
        output.write(report)

def multiplex_leds(cycle):
    global input_buffer

    if cycle == 1: ## Row 1 for dim cycle
        row_1.off()
        if input_buffer[0] == 1:
            col_1.on()
        if input_buffer[1] == 1:
            col_2.on()
        if input_buffer[2] == 1:
            col_3.on()
        if input_buffer[3] == 1:
            col_4.on()
        time.sleep(0.003)
        col_1.off()
        col_2.off()
        col_3.off()
        col_4.off()
        row_1.on()

    if cycle == 2: ## Row 2 for dim cycle
        row_2.off()
        if input_buffer[0] == 1:
            col_1.on()
        if input_buffer[1] == 1:
            col_2.on()
        if input_buffer[2] == 1:
            col_3.on()
        if input_buffer[3] == 1:
            col_4.on()
        time.sleep(0.003)
        col_1.off()
        col_2.off()
        col_3.off()
        col_4.off()
        row_2.on()

    if cycle == 3:
        row_1.off()
        if len(input_buffer) > 1:
            col_1.on()
        if len(input_buffer) > 2:
            col_2.on()
        if len(input_buffer) > 3:
            col_3.on()
        if len(input_buffer) > 4:
            col_4.on()
        time.sleep(0.003)
        col_1.off()
        col_2.off()
        col_3.off()
        col_4.off()
        row_1.on()

    if cycle == 4:
        row_2.off()
        if len(input_buffer) > 5:
            col_1.on()
        if len(input_buffer) > 6:
            col_2.on()
        if len(input_buffer) > 7:
            col_3.on()
        if len(input_buffer) > 8:
            col_4.on()
        time.sleep(0.003)
        col_1.off()
        col_2.off()
        col_3.off()
        col_4.off()
        row_2.on()

def background_loop():
    cycle = 0
    while True:
        cycle += 1
        multiplex_leds(cycle)
        if cycle == 4:
            cycle = 0

background_thread = threading.Thread(target=background_loop, daemon=True)
background_thread.start()
