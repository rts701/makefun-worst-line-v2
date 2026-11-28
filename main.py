import os

ENTRY = "I ran 10,000 simulations of us dating. In all of them, you say yes. Please do not correct me."

# The gate requires 1-140 characters, not only whitespace.
assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 characters"

def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
