import kitronik_klip_motor


travelDistance = 700   
turnTime = 420         


def driveForward():
    kitronik_klip_motor.motor_on(kitronik_klip_motor.Motors.MOTOR1, kitronik_klip_motor.MotorDirection.FORWARD, 100)
    kitronik_klip_motor.motor_on(kitronik_klip_motor.Motors.MOTOR2, kitronik_klip_motor.MotorDirection.FORWARD, 100)

def turnLeft():
    kitronik_klip_motor.motor_on(kitronik_klip_motor.Motors.MOTOR1, kitronik_klip_motor.MotorDirection.REVERSE, 100)
    kitronik_klip_motor.motor_on(kitronik_klip_motor.Motors.MOTOR2, kitronik_klip_motor.MotorDirection.FORWARD, 100)

def turnRight():
    kitronik_klip_motor.motor_on(kitronik_klip_motor.Motors.MOTOR1, kitronik_klip_motor.MotorDirection.FORWARD, 100)
    kitronik_klip_motor.motor_on(kitronik_klip_motor.Motors.MOTOR2, kitronik_klip_motor.MotorDirection.REVERSE, 100)

def Stop():
    kitronik_klip_motor.motor_off(kitronik_klip_motor.Motors.MOTOR1)
    kitronik_klip_motor.motor_off(kitronik_klip_motor.Motors.MOTOR2)


def on_button_pressed_a():

    basic.show_icon(IconNames.HAPPY)
    music.play_melody("C5 G A B C5 G A B ", 120)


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
    

    kitronik_klip_motor.motor_on(kitronik_klip_motor.Motors.MOTOR1, kitronik_klip_motor.MotorDirection.FORWARD, 100)
    kitronik_klip_motor.motor_on(kitronik_klip_motor.Motors.MOTOR2, kitronik_klip_motor.MotorDirection.FORWARD, 15)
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
    basic.show_number(56)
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
    while True:
        basic.show_icon(IconNames.YES)
        music.play_tone(262, 500)
        basic.show_icon(IconNames.SKULL)

input.on_button_pressed(Button.A, on_button_pressed_a)


def on_gesture_shake():
    Stop()
    basic.show_icon(IconNames.ANGRY)
    music.play_tone(988, 1000)
    basic.show_icon(IconNames.GIRAFFE)

input.on_gesture(Gesture.SHAKE, on_gesture_shake)
