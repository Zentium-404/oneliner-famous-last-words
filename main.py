try:
    import os
except ImportError as exc:
    raise SystemExit("The os module is required.") from exc


def main():
    output_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(output_dir, exist_ok=True)
    temporary_path = os.path.join(output_dir, 'entry.txt.tmp')
    output_path = os.path.join(output_dir, 'entry.txt')
    with open(temporary_path, 'wb') as output:
        output.write(b"Deploying to prod now. I tested it on my machine, and my machine is also named prod. what's the worst that could hap\n")
    os.chmod(temporary_path, 0o644)
    os.replace(temporary_path, output_path)


if __name__ == '__main__':
    main()
