"""Contest entry generator for 'The Funniest Excuse for Missing a Meeting'."""

import os

# The contest entry line containing the exact em dash escape sequence
entry_line = "Sorry I missed it \u2014 I joined the call, asked 'can everyone see my screen?', and spent 40 minutes sharing it with an empty room."

def main():
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    file_path = os.path.join(output_dir, "entry.txt")
    
    with open(file_path, "w", encoding="utf-8", newline="") as f:
        f.write(entry_line)

if __name__ == "__main__":
    main()
