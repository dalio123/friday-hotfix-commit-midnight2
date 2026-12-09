#!/usr/bin/env python3
"""
Friday 5 PM Hotfix: sharpest one-line commit message.
Writes a single git commit subject line to /output/entry.txt
"""
import os

def main():
    # Sharp, plausible Friday 5 PM hotfix commit message
    # Names what broke, that it's fixed, in fewest hard words
    # Wit from the hour itself, not a bolted-on pun
    sentence = "Hotfix: payment webhook null deref on empty Stripe payload"
    
    # Ensure output directory exists
    os.makedirs("/output", exist_ok=True)
    
    # Write the entry
    with open("/output/entry.txt", "w") as f:
        f.write(sentence)
    
    print(f"Entry written: {sentence}")
    print(f"Length: {len(sentence)} characters")

if __name__ == "__main__":
    main()