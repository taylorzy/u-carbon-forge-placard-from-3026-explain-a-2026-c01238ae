from pathlib import Path
import sys

def write_entry(destination, text):
    path = Path(destination)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(text.encode('utf-8'))

if __name__ == '__main__':
    destination = sys.argv[1] if len(sys.argv) > 1 else '/output/entry.txt'
    text = 'The staircase gate opened when its latch was squeezed and lifted simultaneously, admitting adults and any child who had studied an adult.'
    write_entry(destination, text)