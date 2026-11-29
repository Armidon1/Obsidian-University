__int64 __fastcall check(const char *userinput)
{
  int i; // [rsp+10h] [rbp-170h]
  int j; // [rsp+14h] [rbp-16Ch]
  int v5; // [rsp+18h] [rbp-168h]
  int k; // [rsp+1Ch] [rbp-164h]
  int m; // [rsp+20h] [rbp-160h]
  int n; // [rsp+24h] [rbp-15Ch]
  int ii; // [rsp+28h] [rbp-158h]
  int jj; // [rsp+2Ch] [rbp-154h]
  _DWORD v11[82]; // [rsp+30h] [rbp-150h]
  unsigned __int64 canary; // [rsp+178h] [rbp-8h]

  canary = __readfsqword(0x28u);
  if ( strlen(s: userinput) != 40 )             // input should be len=40
    return 0;
  for ( i = 0; i <= 9; ++i )                    // i in (0,9)
  {
    for ( j = 0; j <= 3; ++j )                  // j in (0,3)
      v11[4 * i + j] = userinput[4 * i + j];
  }
  for ( k = 0; k <= 9; ++k )
  {
    for ( m = 0; m <= 3; ++m )
    {
      v5 = 0;
      for ( n = 0; n <= 9; ++n )
        v5 += matrix[10 * k + n] * v11[4 * n + m];
      v11[4 * k + 40 + m] = v5;
    } 
  }
  for ( ii = 0; ii <= 9; ++ii )
  {
    for ( jj = 0; jj <= 3; ++jj )
    {
      if ( v11[4 * ii + 40 + jj] != checkycheck[4 * ii + jj] )
        return 0;
    }
  }
  return 1;
}