def parse_csv(filename):
    with open(filename) as f:
        lines = f.read().strip().splitlines()
    return [line.split(",") for line in lines]

