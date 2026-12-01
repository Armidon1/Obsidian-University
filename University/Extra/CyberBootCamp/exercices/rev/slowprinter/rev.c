#include <stdio.h>
#define SIZE 77+61
char enc_flag[78] =
{
  '\x10',
  '\xC7',
  '\xA4',
  'f',
  '\x16',
  '\x89',
  '\xDB',
  '\"',
  '\x17',
  '\xBF',
  '\xDC',
  'Q',
  '\xDA',
  '\x9C',
  '\xD0',
  '\x01',
  '\xEF',
  '~',
  'j',
  '\xA9',
  'H',
  '\xA9',
  '\x8A',
  '\x8A',
  '\xDE',
  '\xBE',
  '\xFB',
  '\xDB',
  '\x15',
  'Q',
  '\x93',
  '\xF7',
  'A',
  '\xE2',
  '\xD5',
  '\xC2',
  '.',
  '\x01',
  '\x97',
  '\xC4',
  '<',
  '\xF8',
  'm',
  '}',
  '\xC1',
  'M',
  '\xCD',
  '\xA0',
  '\xB5',
  '\xFC',
  '\xC8',
  '4',
  'q',
  '\x8C',
  '\x03',
  'p',
  '\v',
  '\x19',
  '\'',
  '\xA4',
  '\x9A',
  'x',
  '\xDA',
  '\xAB',
  '\xFF',
  '>',
  '\x14',
  '\xA2',
  '\xB0',
  '\x19',
  '\xAD',
  '(',
  '*',
  '{',
  '\xE9',
  ':',
  '\xC9',
  '\x99'
};


unsigned long cache[SIZE];


unsigned long not_fibonacci(int a1)
{
    long v2; // rbx

// if ( a1 <= 1 ) return (int)a1;
//   v2 = not_fibonacci((int)(a1 - 1));
//   return v2 + not_fibonacci((int)(a1 - 5));


    

    if ( a1 <= 1 ){
        cache[a1]=a1;
        return (int)a1;
    }
    else if (cache[a1]!=-1) return cache[a1];
    
    else {
        v2 = not_fibonacci((int)(a1 - 1)) + not_fibonacci((int)(a1 - 5));
        cache[a1] = v2;
        return v2;
    }
}

int  main()
{
  unsigned int v4; 
  int i; 
  for (int j=0; j<SIZE;j++)cache[j]=-1;

  for ( i = 0; i <= 77; ++i )
  {
    v4 = not_fibonacci((int)(i + 60));
    printf("%c", v4 ^ (unsigned char)enc_flag[i]);
    fflush(stdout);
  }
  putchar(10);
  return 0;
}