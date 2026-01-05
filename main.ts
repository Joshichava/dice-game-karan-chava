radio.onReceivedNumber(function (receivedNumber) {
    basic.pause(2000)
    basic.showNumber(receivedNumber)
    if (local_val > receivedNumber) {
        basic.showIcon(IconNames.Happy)
    } else if (local_val < receivedNumber) {
        basic.showIcon(IconNames.Sad)
    } else {
        basic.showIcon(IconNames.Confused)
    }
})
input.onGesture(Gesture.Shake, function () {
    local_val = randint(1, 6)
    basic.showNumber(local_val)
    radio.sendNumber(local_val)
})
let local_val = 0
radio.setGroup(1)
