from collections import Counter 

def count_failures(path):
    failures = Counter()
    with open(path) as f:
        for line in f:
            if "Failed password" in line:
                failures[line.split()[-1]] += 1 # assumes the IP is the last word
    return failures

if __name__ == "__main__":
    for ip, n in count_failures ("auth.log").items():
        if n >= 5:
            print(f"Suspicious: {ip} ({n} failures)")