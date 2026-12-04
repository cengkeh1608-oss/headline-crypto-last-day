import os

def headline():
    subject = "Bitcoin Closes at $0.00 After Final Trade"
    kicker = "One Satoshi, Bought by a Bot Named Greg"
    text = subject + ": " + kicker
    assert 1 <= len(text) <= 200
    return text


HEADLINE = headline()


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(HEADLINE + "\n")


if __name__ == "__main__":
    main()
