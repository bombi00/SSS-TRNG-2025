from pynput import mouse, keyboard
import matplotlib.pyplot as plt
import time 
import numpy as np

def mouse_plot():
    controller = mouse.Controller()
    x_coo = []
    y_coo = []
    print("\nMove the mouse")
    time.sleep(1)
    start_time = time.time()
    end_time = start_time + 10

    while time.time() < end_time:
        x, y = controller.position 
        x_coo.append(x)
        y_coo.append(y)
        #time.sleep(0.1)

    plt.title("Mouse coordinates")
    plt.scatter(x_coo, y_coo, s=0.5)
    plt.xlabel("X")
    plt.ylabel("Y")
    plt.show()

    bit_m = np.zeros(len(x_coo))
    for i in range(len(x_coo)):
        val = int(x_coo[i] + y_coo[i])
        bit_m[i] = val % 2

    plt.title("Mouse movement into bits")
    plt.plot(range(len(x_coo)), bit_m)
    plt.xlabel("Bit value")
    plt.ylabel("lenght")
    plt.show()

def keyboard_plot():
    timestamps_ns = []

    def on_press(key):
        timestamps_ns.append(time.perf_counter_ns())

    print("\nPress on the keyboard")
    time.sleep(1)

    listener = keyboard.Listener(on_press=on_press)
    listener.start()
    
    start_time = time.time()
    end_time = start_time + 10

    while time.time() < end_time:
        time.sleep(0.05)

    listener.stop()

    bit_k = np.zeros(len(timestamps_ns))
    
    for i, ts in enumerate(timestamps_ns):
        bit_k[i] = ts % 2

    plt.figure(figsize=(10, 4))
    plt.title("Keyboard into bits")
    plt.plot(range(len(timestamps_ns)), bit_k)
    plt.xlabel("lenght")
    plt.ylabel("Bit value")
    plt.show()

def sys_plot():
    sys_bits = []
    perf_counter = time.perf_counter_ns
    last_time = perf_counter()
    time.sleep(1)
    start_time = time.time()
    end_time = start_time + 10
    
    
    while time.time() < end_time:
        current_time = perf_counter()
        delta = current_time - last_time
        last_time = current_time
        
        sys_bits.append(delta & 1)
        if time.time() < end_time:
            sys_bits.append((delta >> 1) & 1)
            time.sleep(0.1)
    
    plt.figure(figsize=(10, 4))
    plt.title("System into bits")
    plt.plot(range(len(sys_bits)), sys_bits)
    plt.xlabel("lenght")
    plt.ylabel("Bit value")
    plt.show()


if __name__ == "__main__":
    print("\nWhat do you want to visualize?\n1. Mouse\n2. Keyboard\n3. System")
    x = input()
    if x == "1":
        mouse_plot()
    elif x == "2":
        keyboard_plot()
    elif x == "3":
        sys_plot()