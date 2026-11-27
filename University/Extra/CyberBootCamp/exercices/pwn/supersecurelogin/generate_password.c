#include <stdio.h>
#include <stdlib.h>
#include <time.h>

char* create_password() {
    char *v2 = malloc(32);
    for (int i = 0; i <= 30; ++i)
        v2[i] = rand() % 94 + 32;
    v2[31] = 0;
    return v2;
}

int main(int argc, char **argv) {
    unsigned seed = (argc > 1) ? atoi(argv[1]) : time(NULL);
    srand(seed);
    printf("%s\n", create_password());
}