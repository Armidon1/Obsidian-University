int __fastcall main(int argc, const char **argv, const char **envp)
{
  unsigned int v3; // eax
  char v5; // [rsp+3h] [rbp-4Dh] BYREF
  int user_input; // [rsp+4h] [rbp-4Ch] BYREF
  FILE *stream; // [rsp+8h] [rbp-48h]
  char *s2; // [rsp+10h] [rbp-40h]
  char *password; // [rsp+18h] [rbp-38h]
  char s[40]; // [rsp+20h] [rbp-30h] BYREF
  unsigned __int64 v11; // [rsp+48h] [rbp-8h]

  v11 = __readfsqword(0x28u);
  setvbuf(stream: stdout, buf: nullptr, modes: 2, n: 0);
  setvbuf(stream: stdin, buf: nullptr, modes: 2, n: 0);
  v3 = time(timer: nullptr);
  srand(seed: v3);
  s2 = "admin";
  password = create_password();
  puts(s: "Please Login. Super Secure.");
  ins_username(u1: &u);
  ins_password(a1: &u);
  while ( 1 )
  {
    show_menu();
    __isoc99_scanf(a1: "%d%c", &user_input, &v5);
    if ( user_input == 4 )                      // exit
      break;
    if ( user_input > 4 )                       // error input
      goto LABEL_15;
    switch ( user_input )
    {
      case 3:
        if ( strncmp(s1: u.username, s2, n: 32u) == 0 && strncmp(s1: u.password, s2: password, n: 32u) == 0 )
        {
          stream = fopen(filename: "flag.txt", modes: "r");
          fgets(s, n: 32, stream);
          puts(s: "\n-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-");
          puts(s: "\tYou did it again?? Btw here is your flag:");
          printf(format: "\t%s\n", s);
          puts(s: "-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-");
          fflush(stream: stdout);
        }
        else                                    // ahahah questa volta non posso usare 0
        {
          puts(s: "\n-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-");
          puts(s: "\tNot this time!");
          puts(s: "-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-");
          fflush(stream: stdout);
        }
        break;
      case 1:
        ins_username(u1: &u);                   // 1 chagneg username
        break;
      case 2:
        ins_password(a1: &u);                   // 2 change password
        break;
      default:
LABEL_15:
        puts(s: "Invalid choice!");
        fflush(stream: stdout);
        break;
    }
  }
  puts(s: "Bye!");
  fflush(stream: stdout);
  return 0;
}