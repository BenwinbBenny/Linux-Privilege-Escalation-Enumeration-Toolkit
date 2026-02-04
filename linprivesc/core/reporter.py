def init_report(path: str):
    with open(path, "w"):
        pass


def write_report(path: str, title: str, data: list):
    with open(path, "a") as f:
        f.write("\n" + "=" * 60 + "\n")
        f.write(f"{title}\n")
        f.write("=" * 60 + "\n")

        for entry in data:
            for line in str(entry).splitlines():
                f.write(f"  {line}\n")
