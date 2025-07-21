// gcc ret2text.c -o ret2text -fno-stack-protector -no-pie -z lazy
// just ret2text and gadgets
#include<stdio.h>
#include<stdlib.h>
#include<unistd.h>
void bufinit() {
    setvbuf(stdout, NULL, _IONBF, 0);
    setvbuf(stdin, NULL, _IONBF, 0);
    setvbuf(stderr, NULL, _IONBF, 0);
    alarm(100);
}
int main() {
    bufinit();
    int input[0x10];
    read(0, input, 0x100);
    if (input[2]%2025==2025)
        system("/bin/sh\x00");
    else
        puts("no!");
    return 0;
}
