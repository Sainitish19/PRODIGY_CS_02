from PIL import Image
import sys
import random

def xor_image(infile, outfile, key):
    """
    XOR each RGB channel with key (0-255).
    Same function works for encrypt & decrypt.
    """
    img = Image.open(infile).convert('RGB')
    pixels = img.load()

    w, h = img.size
    for x in range(w):
        for y in range(h):
            r, g, b = pixels[x, y]
            pixels[x, y] = ((r ^ key) % 256, (g ^ key) % 256, (b ^ key) % 256)

    img.save(outfile)
    print("Saved:", outfile)


def swap_pixels(infile, outfile, seed):
    """
    Simple pixel shuffle using a seed (demo only, not secure).
    """
    img = Image.open(infile).convert('RGB')
    w, h = img.size

    data = list(img.getdata())
    random.seed(seed)

    idxs = list(range(len(data)))
    random.shuffle(idxs)

    shuffled = [data[i] for i in idxs]

    out = Image.new('RGB', (w, h))
    out.putdata(shuffled)
    out.save(outfile)
    print("Saved swapped:", outfile)


def print_usage():
    print("Usage:")
    print("  python image_encrypt.py xor input.jpg encrypted.jpg 23")
    print("  python image_encrypt.py xor encrypted.jpg decrypted.jpg 23")
    print("  python image_encrypt.py swap input.jpg swapped.jpg 99")


if __name__ == '__main__':
    if len(sys.argv) < 5:
        print_usage()
        sys.exit(1)

    mode = sys.argv[1].lower()
    infile = sys.argv[2]
    outfile = sys.argv[3]
    key = int(sys.argv[4])

    if mode == 'xor':
        xor_image(infile, outfile, key)

    elif mode == 'swap':
        swap_pixels(infile, outfile, key)

    else:
        print("Unknown mode")
        print_usage()
