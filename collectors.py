import time
import numpy as np
from pynput import mouse, keyboard
from collections import deque

class BaseCollector:
    def start(self): 
        pass
    def stop(self): 
        pass
    def collect(self, target_count): 
        return np.array([])

class MouseEntropyCollector(BaseCollector):
    def collect(self, target_count):
        x_coo = []
        y_coo = []
        controller = mouse.Controller()

        while len(x_coo) < target_count:
            x, y = controller.position
            x_coo.append(x)
            y_coo.append(y)

        bit_m = np.zeros(len(x_coo))
        for i in range(len(x_coo)):
            val = int(x_coo[i] + y_coo[i])
            bit_m[i] = val % 2
        return bit_m

class KeyboardEntropyCollector(BaseCollector):
    def __init__(self):
        self.buffer = deque()
        self.listener = None

    def start(self):
        if not self.listener:
            self.listener = keyboard.Listener(on_press=self.on_press)
            self.listener.start()

    def stop(self):
        if self.listener:
            self.listener.stop()
            self.listener = None
        
    def on_press(self, key):
        self.buffer.append(time.perf_counter_ns())

    def collect(self, target_count):

        collected_timestamps = []
        
        while len(collected_timestamps) < target_count:
            if self.buffer:
                collected_timestamps.append(self.buffer.popleft())
            else:
                break
        
        bit_k = np.zeros(len(collected_timestamps))
        for i, ts in enumerate(collected_timestamps):
            bit_k[i] = ts % 2
        return bit_k

class SystemEntropyCollector(BaseCollector):
    def collect(self, target_count):
        sys_bits = []
        perf_counter = time.perf_counter_ns
        last_time = perf_counter()
        
        while len(sys_bits) < target_count:
            current_time = perf_counter()
            delta = current_time - last_time
            last_time = current_time
            
            sys_bits.append(delta & 1)
            if len(sys_bits) < target_count:
                sys_bits.append((delta >> 1) & 1)
        return np.array(sys_bits)