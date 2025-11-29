\# PRODIGY\_CS\_02 - Image Pixel Encryption (XOR)



\## Objective

Implement a simple image encryption/decryption demo using pixel-level manipulation (XOR).



\## Tools

\- Python 3.x

\- Pillow (PIL)



\## How to run

1\. Install Pillow:

&nbsp;  

&nbsp;  py -m pip install pillow



2\. Encrypt:



Copy code

python image\_encrypt.py xor input.jpg encrypted.jpg 23



3\. Decrypt:



Copy code

python image\_encrypt.py xor encrypted.jpg decrypted.jpg 23



**Notes \& Ethics**



This demo uses simple XOR on RGB channels for learning and is reversible with the same key.



This is not secure encryption and is only for educational purposes.



Always test on your own images and never use other people’s images without consent.



**What I learned**

Pixel-level image manipulation with Pillow



File I/O and image conversion to RGB



Reversible transformations using XOR



Evidence

See /screenshots for code, terminal output and images.

