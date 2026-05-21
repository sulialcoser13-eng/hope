function turnLeft () {
    kitronik_klip_motor.motorOn(kitronik_klip_motor.Motors.Motor1, kitronik_klip_motor.MotorDirection.Reverse, 100)
    kitronik_klip_motor.motorOn(kitronik_klip_motor.Motors.Motor2, kitronik_klip_motor.MotorDirection.Forward, 100)
}
input.onButtonPressed(Button.A, function () {
    basic.showIcon(IconNames.Happy)
    music.playMelody("C5 G A B C5 G A B ", 120)
    driveForward()
    basic.pause(travelDistance * 2.5)
    turnLeft()
    basic.pause(turnTime)
    driveForward()
    basic.pause(travelDistance * 3.5)
    turnLeft()
    basic.pause(turnTime)
    driveForward()
    basic.pause(travelDistance * 1.2)
    kitronik_klip_motor.motorOn(kitronik_klip_motor.Motors.Motor1, kitronik_klip_motor.MotorDirection.Forward, 100)
    kitronik_klip_motor.motorOn(kitronik_klip_motor.Motors.Motor2, kitronik_klip_motor.MotorDirection.Forward, 15)
    basic.pause(5800)
    driveForward()
    basic.pause(travelDistance * 0.5)
    turnRight()
    basic.pause(turnTime)
    driveForward()
    basic.pause(travelDistance * 2.5)
    turnRight()
    basic.pause(turnTime)
    driveForward()
    basic.pause(travelDistance * 4.5)
    Stop()
    basic.showNumber(56)
    basic.pause(5000)
    turnRight()
    basic.pause(turnTime)
    driveForward()
    basic.pause(travelDistance * 3)
    turnRight()
    basic.pause(turnTime)
    driveForward()
    basic.pause(travelDistance * 1.5)
    Stop()
    while (true) {
        basic.showIcon(IconNames.Yes)
        music.playTone(262, 500)
        basic.showIcon(IconNames.Skull)
    }
})
function turnRight () {
    kitronik_klip_motor.motorOn(kitronik_klip_motor.Motors.Motor1, kitronik_klip_motor.MotorDirection.Forward, 100)
    kitronik_klip_motor.motorOn(kitronik_klip_motor.Motors.Motor2, kitronik_klip_motor.MotorDirection.Reverse, 100)
}
input.onGesture(Gesture.Shake, function () {
    Stop()
    basic.showIcon(IconNames.Angry)
    music.playTone(988, 1000)
    basic.showIcon(IconNames.Giraffe)
})
function driveForward () {
    kitronik_klip_motor.motorOn(kitronik_klip_motor.Motors.Motor1, kitronik_klip_motor.MotorDirection.Forward, 100)
    kitronik_klip_motor.motorOn(kitronik_klip_motor.Motors.Motor2, kitronik_klip_motor.MotorDirection.Forward, 100)
}
function Stop () {
    kitronik_klip_motor.motorOff(kitronik_klip_motor.Motors.Motor1)
    kitronik_klip_motor.motorOff(kitronik_klip_motor.Motors.Motor2)
}
let turnTime = 0
let travelDistance = 0
travelDistance = 700
turnTime = 420
