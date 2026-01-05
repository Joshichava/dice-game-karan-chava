def on_received_number(receivedNumber):
    basic.pause(2000)
    basic.show_number(receivedNumber)
    if local_val > receivedNumber:
        basic.show_icon(IconNames.HAPPY)
    elif local_val < receivedNumber:
        basic.show_icon(IconNames.SAD)
    else:
        basic.show_icon(IconNames.CONFUSED)
radio.on_received_number(on_received_number)

def on_gesture_shake():
    global local_val
    local_val = randint(1, 6)
    basic.show_number(local_val)
    radio.send_number(local_val)
input.on_gesture(Gesture.SHAKE, on_gesture_shake)

local_val = 0
radio.set_group(1)