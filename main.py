import dht
import time, utime, struct
from machine import Pin, SPI, UART, ADC, I2C, PWM

s1 = Pin(4, Pin.IN)
s2 = Pin(7, Pin.IN)
s3 = Pin(8, Pin.IN)
s4 = Pin(9, Pin.IN)

# === Buzzer pin ===
buzzer = Pin(28,Pin.OUT)

# === Servo Motors ===
servo1 = PWM(Pin(3))
servo2 = PWM(Pin(17))

servo1.freq(50)
servo2.freq(50)

def servo_angle(angle)
    duty = int(1638 + (angle180)6553)
    servo1.duty_u16(duty)
    servo2.duty_u16(duty)

rs = Pin(10, Pin.OUT)
e = Pin(11, Pin.OUT)
d4 = Pin(12, Pin.OUT)
d5 = Pin(13, Pin.OUT)
d6 = Pin(14, Pin.OUT)
d7 = Pin(15, Pin.OUT)

def pulseE()
    e.value(1)
    utime.sleep_us(40)
    e.value(0)
    utime.sleep_us(40)

def send2LCD4(BinNum)
    d4.value((BinNum & 0b00000001)  0)
    d5.value((BinNum & 0b00000010)  1)
    d6.value((BinNum & 0b00000100)  2)
    d7.value((BinNum & 0b00001000)  3)
    pulseE()

def send2LCD8(BinNum)
    d4.value((BinNum & 0b00010000)  4)
    d5.value((BinNum & 0b00100000)  5)
    d6.value((BinNum & 0b01000000)  6)
    d7.value((BinNum & 0b10000000)  7)
    pulseE()
    d4.value((BinNum & 0b00000001)  0)
    d5.value((BinNum & 0b00000010)  1)
    d6.value((BinNum & 0b00000100)  2)
    d7.value((BinNum & 0b00001000)  3)
    pulseE()

def setUpLCD()
    rs.value(0)
    send2LCD4(0b0011)
    send2LCD4(0b0011)
    send2LCD4(0b0011)
    send2LCD4(0b0010)
    send2LCD8(0b00101000)
    send2LCD8(0b00001100)
    send2LCD8(0b00000110)
    send2LCD8(0b00000001)
    utime.sleep_ms(2)

# === LCD INIT ===
setUpLCD()
rs.value(1)
for x in 'WELCOME'
    send2LCD8(ord(x))
time.sleep(2)

servo_angle(0)

# === Main Loop ===
while True
    time.sleep(1)

    sval1 = 1-s1.value()
    sval2 = 1-s2.value()
    sval3 = 1-s3.value()
    sval4 = 1-s4.value()

    total = sval1 + sval2 + sval3 + sval4
    print(S1, sval1, S2, sval2, S3, sval3, S4, sval4,  Total, total)

    setUpLCD()

    if total == 4
        buzzer.value(1)
        servo_angle(90)

        rs.value(1)
        for x in OVER CROWD
            send2LCD8(ord(x))

    elif total == 3
        buzzer.value(0)
        servo_angle(0)

        rs.value(1)
        for x in MEDIUM CROWD
            send2LCD8(ord(x))

    else
        buzzer.value(0)
        servo_angle(0)

        rs.value(1)
        for x in S1 + str(sval1) +  S2 + str(sval2)
            send2LCD8(ord(x))

        rs.value(0)
        send2LCD8(0b11000000)

        rs.value(1)
        for x in S3 + str(sval3) +  S4 + str(sval4)
            send2LCD8(ord(x))