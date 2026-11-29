
unsigned __int64 lottery()
{
  int random_number; // [rsp+Ch] [rbp-24h] BYREF
  char username[24]; // [rsp+10h] [rbp-20h] BYREF
  unsigned __int64 canary; // [rsp+28h] [rbp-8h]

  canary = __readfsqword(0x28u);
  random_number = rand();
  printf(format: "Here's your ticket entry! %d\nCan you tell me your name?", (unsigned int)&random_number);
  read(fd: 0, buf: username, nbytes: 32u);      // BOF: sizeof(username)=24 but i can insert 32 ytes
  puts(s: "Thank you! The lottery will start in a few seconds!");
  sleep(seconds: 5u);
  if ( random_number != 0 )
  {
    puts(s: "Sorry, bet more next time!");
  }
  else
  {
    puts(s: "Congratulations! You won the lottery!");
    win();
  }
  return canary - __readfsqword(0x28u);
}

int job()
{
  return puts(s: "Great choice!\nBut sometimes you gotta risk to achieve something...");
}


int __fastcall main(int argc, const char **argv, const char **envp)
{
  unsigned int user_input; // [rsp+Ch] [rbp-4h]

  printf(
    format: "Hello dear guest!\n"
    "Welcome to the Flag lottery!\n"
    "What would you like to do?\n"
    "1] Partecipate\n"
    "2] Get a job and do something with my life.\n"
    ">");
  __isoc99_scanf(a1: "%d", user_input);
  if ( user_input == 1 )
  {
    lottery();
  }
  else if ( user_input == 2 )
  {
    job();
  }
  else
  {
    puts(s: "people who aren't resolute go to hell. Didn't Dante teach you anything?!");
  }
  return 0;
}