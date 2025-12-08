from machine import Pin, ADC
import time

ldr = ADC(Pin(34))
ldr.atten(ADC.ATTN_11DB)
led = Pin(2, Pin.OUT)

THRESHOLD = 2000

while True:
    light_value = ldr.read()
    if light_value < THRESHOLD:
        led.value(1)
    else:
        led.value(0)
    print(f"{light_value},{led.value()}")
    time.sleep(1)

