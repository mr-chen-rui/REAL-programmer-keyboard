from gpiozero import Button
from signal import pause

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

def multiplex_leds():
    global input_buffer
    
