import os

LINE = "I've dropped the production database, but the delete ran in 4 ms at p99, so I'm closing this incident as a performance win."


def main():
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    path = os.path.join(out_dir, 'entry.txt')
    with open(path, 'w', encoding='utf-8', newline='') as f:
        f.write(LINE)


if __name__ == '__main__':
    main()
