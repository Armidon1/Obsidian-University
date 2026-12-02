#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <openssl/aes.h>
#include <time.h>

#define AES_BLOCK_SIZE 16

void decrypt_file(const char *input_file, const char *output_file, const unsigned char *key) {
    FILE *input_fp = fopen(input_file, "rb");
    if (!input_fp) {
        fprintf(stderr, "Errore nell'apertura del file di input.\n");
        exit(EXIT_FAILURE);
    }

    FILE *output_fp = fopen(output_file, "wb");
    if (!output_fp) {
        fclose(input_fp);
        fprintf(stderr, "Errore nell'apertura del file di output.\n");
        exit(EXIT_FAILURE);
    }

    AES_KEY aes;
    if (AES_set_decrypt_key(key, 128, &aes) < 0) {
        fclose(input_fp);
        fclose(output_fp);
        fprintf(stderr, "Errore nell'impostazione della chiave di decifratura.\n");
        exit(EXIT_FAILURE);
    }

    unsigned char plaintext[AES_BLOCK_SIZE];
    unsigned char ciphertext[AES_BLOCK_SIZE];

    int bytes_read;
    while ((bytes_read = fread(ciphertext, 1, AES_BLOCK_SIZE, input_fp)) > 0) {
        AES_decrypt(ciphertext, plaintext, &aes);
        fwrite(plaintext, 1, bytes_read, output_fp);
    }

    fclose(input_fp);
    fclose(output_fp);
}

void encrypt_file(const char *input_file, const char *output_file, const unsigned char *key) {
    FILE *input_fp = fopen(input_file, "rb");
    if (!input_fp) {
        fprintf(stderr, "Errore nell'apertura del file di input.\n");
        exit(EXIT_FAILURE);
    }

    FILE *output_fp = fopen(output_file, "wb");
    if (!output_fp) {
        fclose(input_fp);
        fprintf(stderr, "Errore nell'apertura del file di output.\n");
        exit(EXIT_FAILURE);
    }

    AES_KEY aes;
    if (AES_set_encrypt_key(key, 128, &aes) < 0) {
        fclose(input_fp);
        fclose(output_fp);
        fprintf(stderr, "Errore nell'impostazione della chiave di cifratura.\n");
        exit(EXIT_FAILURE);
    }

    unsigned char plaintext[AES_BLOCK_SIZE];
    unsigned char ciphertext[AES_BLOCK_SIZE];

    int bytes_read;
    while ((bytes_read = fread(plaintext, 1, AES_BLOCK_SIZE, input_fp)) > 0) {
        if (bytes_read < AES_BLOCK_SIZE) {
            memset(plaintext + bytes_read, 0, AES_BLOCK_SIZE - bytes_read); 
        }
        AES_encrypt(plaintext, ciphertext, &aes);
        fwrite(ciphertext, 1, AES_BLOCK_SIZE, output_fp);
    }

    fclose(input_fp);
    fclose(output_fp);
}

int main(int argc, char** argv) {
    const char *input_file = argv[1];
    const char *output_file = argv[2];

    unsigned char aes_key[AES_BLOCK_SIZE];

    srand(time(NULL));

    for (int i = 0; i < AES_BLOCK_SIZE; ++i)
        aes_key[i] = rand() % 256;

    encrypt_file(input_file, output_file, aes_key);

    printf("File successfully encrypted!\n");

    return 0;
}
