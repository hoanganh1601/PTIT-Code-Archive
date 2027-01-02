if __name__ == '__main__':
    ds = set()

    with open('CONTACT.in', 'r') as f:
        for line in f:
            email = line.strip().lower()
            ds.add(email)

    for email in sorted(ds):
        print(email)