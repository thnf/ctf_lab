from pwn import *
context(arch='amd64', os='linux', log_level='debug')
s=remote("139.159.246.128",60041)
for i in range(200):
    s.recvuntil(b"===\n")
    dat=eval(s.recvuntil(b"=")[:-1])
    print(dat)
    s.sendline(str(dat).encode())
s.interactive()
