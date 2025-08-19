def parse(filename, delimiter=",", comment="#"):
    result = []
    with open(filename) as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith(comment):
                continue
