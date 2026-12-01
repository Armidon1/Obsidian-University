#include <stdio.h>
#include <string.h>

unsigned char lookup[] =
{
  116, 127, 176,  27, 196, 212,  76, 206,  72, 114, 
  226, 116, 232,  83,  34, 168, 124,  97, 142,  90, 
  215, 185,  68,  42,  29, 232,  38, 190,  67, 226, 
  164,   0,  82, 187,   2, 118, 166, 204,  41, 218, 
  219, 181, 147, 147, 191,  46, 255, 155, 101, 110, 
    0,   0,   0,   0,   0,   0,   0,   0,   0,   0, 
    0,   0,   0,   0
};

int main (){
  int v2; 
  int v3;
  int i;
  int j;
  char dest[64]; 
  char v7[50];
  unsigned int v8; 
  
  *(long *)v7 = 0xA7BBA2BEC5A6CE48LL;
  *(long *)&v7[8] = 0x1C650800A912193DLL;
  *(long *)&v7[16] = 0x9D72AC7347173351LL;
  *(long *)&v7[24] = 0x8D05792011955BFELL;
  *(long *)&v7[32] = 0x70EF9E5F1D85FBE6LL;
  *(long *)&v7[40] = 0x23A1A2CC5D3A2B14LL;
  *(char *)&v7[48] = 188;

  memcpy(dest, v7, 49);

  v2 = 0;
  v3 = 1;
  for ( i = 0; i < 49; ++i ){
    for ( j = i; j <= i + 24; ++j ){
        dest[i] ^= lookup[(v3 + j) % 50];
        v3 = 2 * v3 % 10000;
    }
  }
  printf("%s\n", dest);
  return 0;
}