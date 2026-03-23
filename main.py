import argparse
from manifest import generate_manifest, check_integrity
from crypto_utils import generate_keys, sign_manifest, verify_signature

def main():
    parser = argparse.ArgumentParser(description="TrustVerify CLI Tool")

    parser.add_argument("--generate-manifest", action="store_true", help="Generate metadata.json")
    parser.add_argument("--check", action="store_true", help="Check file integrity")
    parser.add_argument("--generate-keys", action="store_true", help="Generate RSA keys")
    parser.add_argument("--sign", action="store_true", help="Sign metadata.json")
    parser.add_argument("--verify", action="store_true", help="Verify signature")

    args = parser.parse_args()

    if args.generate_manifest:
        generate_manifest("sender_side/")

    elif args.check:
        check_integrity()

    elif args.generate_keys:
        generate_keys()

    elif args.sign:
        sign_manifest()

    elif args.verify:
        verify_signature()

    else:
        print("No valid argument provided. Use -h for help.")

if __name__ == "__main__":
    main()