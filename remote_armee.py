from machine import Pin, Timer, ADC,UART

from time import sleep



read = False


input = Pin(21, Pin.IN) 

tension = ADC(Pin(4))
courant = ADC(Pin(2))
courant.atten(ADC.ATTN_11DB) 
tension.atten(ADC.ATTN_11DB) 



def timer_callback(timer):
    global read
    read = True



timer0 = Timer(0)


taille = 9
i=0

dep = False
C = []
V = []
def read_adcs():
    global i
    global taille
    global C
    global V
    global dep
    global input
    c = 0
    v = 0
    samples = 2**taille
    for _ in range(samples):
        c += courant.read()
        v += tension.read()
    c = c // samples  # average value
    v = v // samples  # average value
    dep = dep or c > 500
    if not dep:
        if i < 200:
            C.append(c)
            V.append(v)
            print(f"i={i} c={c} v={v} (waiting for dep)")
            i += 1
        else:
            C.pop(0)
            V.pop(0)
            C.append(c)
            V.append(v)
            print(f"{len(C)} {len(V)} i={i} c={c} v={v} (waiting for dep)")
    else:
        if i <= 8000:
            C.append(c)
            V.append(v)
            print(f"i={i} c={c} v={v}")
            i += 1

timer0.init(mode=Timer.PERIODIC, period=200, callback=timer_callback)

while not input.value():
    print("Waiting for read signal...")
    while (not read):
        sleep(0.0001)
    read = False
    read_adcs()
timer0.deinit()

ack=False
while not ack:
    for j in range(len(C)):
        index = j % (2**15)
        cr= C[j] % 2**15
        vr= V[j] % 2**15
        print(f"{index};{cr};{vr};")
        
    print('555555')
    sleep(2)
