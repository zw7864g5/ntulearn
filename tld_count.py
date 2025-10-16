import re


def main() -> None:
    file_name = input("Enter file name: ").strip()

    try:
        with open(file_name, "r", encoding="utf-8") as handle:
            tld_counts: dict[str, int] = {}

            # Directly capture the top-level domain (TLD) from 'From ' lines
            # Example match: 'From ... user@domain.co.za ...' -> captures 'za'
            tld_regex = re.compile(r"^From\s+\S+@(?:\S+\.)*(\w+)\b")

            for line in handle:
                # Use re.findall() to directly extract TLDs (no split() on its output)
                matches = tld_regex.findall(line)
                if not matches:
                    continue

                # There will be at most one TLD per matching line; loop keeps logic simple
                for tld in matches:
                    tld_counts[tld] = tld_counts.get(tld, 0) + 1

        # Sort by count in ascending order using the key parameter
        for tld, count in sorted(tld_counts.items(), key=lambda item: item[1]):
            print("{:<25}{:>3}".format(tld, count))

    except FileNotFoundError:
        print("File cannot be opened:", file_name)


if __name__ == "__main__":
    main()
