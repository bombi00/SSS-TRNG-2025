from trng import TRNG
import time

def run_experiment(seq_length, sources, filename):
    print(f"{'='*60}")

    trng = TRNG()
    start_time = time.time()
    random_seq = trng.generate_sequence(seq_length, sources=sources)
    final_time = time.time() - start_time
    print(f"\ntime: {final_time:.2f} seconds")

    trng.save_to_file(random_seq, filename)

def main():
    n_bit = 1000000
    print("Starting generation")
    time.sleep(1)
    for i in range(10):
        run_experiment(n_bit, sources=['mouse', 'keyboard', 'system'], filename=f"trng_i{i}.txt")
        print("\nAgain in 1 second")
        time.sleep(1)

if __name__ == "__main__":
    main()
