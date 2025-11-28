import numpy as np
import time
from pool import EntropyPool
from concurrent.futures import ThreadPoolExecutor
from collectors import MouseEntropyCollector, SystemEntropyCollector, KeyboardEntropyCollector

class TRNG:
    def __init__(self):
        self.pool = EntropyPool()
        self.collectors_map = {
            'mouse': MouseEntropyCollector(),
            'keyboard': KeyboardEntropyCollector(),
            'system': SystemEntropyCollector()
        }
        self.executor = None
        self.futures = {}

    def start_collectors(self, sources):
        for src in sources:
            if src in self.collectors_map:
                self.collectors_map[src].start()
        
        self.futures = {}
        self.executor = ThreadPoolExecutor(max_workers=len(sources))

    def stop_collectors(self):
        for collector in self.collectors_map.values():
            collector.stop()
        if self.executor:
            self.executor.shutdown(wait=False)

    def process_futures(self, sources, samples_target):
        for src in sources:
            if src not in self.collectors_map:
                continue

            if src in self.futures:
                future = self.futures[src]
                
                if future.done():
                    bits = future.result()
                    if len(bits) > 0:
                        self.pool.add_source(bits)
                    del self.futures[src]

            if src not in self.futures:
                collector = self.collectors_map[src]
                
                if src == 'keyboard':
                    actual_target = 5
                if src == 'mouse':
                    actual_target = 50 
                else:
                    actual_target = samples_target

                self.futures[src] = self.executor.submit(collector.collect, actual_target)

    def generate_sequence(self, length_bits, sources=['system']):
        final_sequence = np.array([], dtype=int)
        chunk = 4096 
        
        try:
            self.start_collectors(sources)
            
            while len(final_sequence) < length_bits:
                self.process_futures(sources, chunk)
                
                if len(self.pool.raw_bits) == 0:
                    time.sleep(0.001) 
                    continue

                new_bits = self.pool.get_final_sequence()
                final_sequence = np.concatenate((final_sequence, new_bits))
                
                self.pool = EntropyPool()
                print(f"\rWait...", end="", flush=True)

        except KeyboardInterrupt:
            print("\nInterrupt.")
        finally:
            self.stop_collectors()

        return final_sequence[:length_bits]
    
    def save_to_file(self, sequence, filename="random_sequence.txt"):
        bin_str = "".join(sequence.astype(str))
        with open(filename, "w") as f:
            f.write(bin_str)
        print(f"Saved in {filename}")