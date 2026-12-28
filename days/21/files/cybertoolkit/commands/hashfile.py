import hashlib
import hmac

HELP = "Hash a file or verify its checksum"


def hash_file(path, algorithm="sha256"):
    digest = hashlib.new(algorithm)
    with open(path, "rb") as file:
        for block in iter(lambda: file.read(65536), b""):
            digest.update(block)
    return digest.hexdigest()


def add_arguments(parser):
    parser.add_argument("file")
    parser.add_argument("--algorithm", choices=("sha256", "sha512", "sha1", "md5"), default="sha256")
    parser.add_argument("--expect", help="checksum the file should have")


def run(args):
    actual = hash_file(args.file, args.algorithm)
    print(f"{args.algorithm}: {actual}")
    if args.expect:
        matches = hmac.compare_digest(actual.encode(), args.expect.strip().lower().encode())
        print("MATCH" if matches else "DOES NOT MATCH")
        return 0 if matches else 1
