#include <stdio.h>
#include <stdlib.h>

unsigned int c[] = {0, 0, 7, 7};
unsigned int t[] = {23};
unsigned int s[] = {12,0,0,0,0};
long int a = 94489280527;

struct node { char value; struct node *next; };

void flag(struct node *node){
    if (node == NULL) printf("\n");
    else{
        printf("%c", node->value);
        node = node->next;
        flag(node);
    }
}

struct node* garfield(struct node **a1, char a2)
{
  struct node *result; // rax
  struct node *ptr; // [rsp+18h] [rbp-8h]

  result = *a1;
  ptr = *a1;
  if ( *a1 != NULL )
  {
    if ( a2 == ptr->value )
    {
      *a1 = ptr->next;\
      free(ptr);
      return garfield(a1, a2);
    }
    else
    {
      return garfield(&ptr->next, a2);
    }
  }
  return result;
}

struct node *sylvester(struct node **node, char a2, char a3)
{
  struct node *result; // rax
  struct node *temp; // [rsp+18h] [rbp-8h]

  result = *node;
  temp = *node;
  if ( *node != NULL )
  {
    if ( a2 == temp->value )
      temp->value = a3;
    return sylvester(&temp->next, a2, a3);
  }
  return result;
}

struct node **nyan_cat(struct node **nodo, char carattere, int globale)
{
  struct node **result; // rax
  struct node *temp; // [rsp+10h] [rbp-10h]
  struct node *v7; // [rsp+18h] [rbp-8h]

  result = (struct node **)*nodo;
  temp = *nodo;
  if ( *nodo != NULL )
  {
    if ( globale != 0 )
    {
      return nyan_cat(&temp->next, carattere, globale - 1);
    }
    else
    {
      v7 = (struct node *)malloc(0x10u);
      v7->value = carattere;
      v7->next = temp;
      *nodo = v7;
      return nodo;
    }
  }
  return result;
}

struct node *create(char *a1)
{
  struct node *list; // [rsp+18h] [rbp-8h]

  if ( a1 == NULL || *a1 == 0 )
    return NULL;
  list = (struct node *)malloc(16);
  list->value = *a1;
  list->next = create(a1 + 1);
  return list;
}

int main(int argc, const char **argv, const char **envp)
{
  int i;
  int j;
  int k;
  int m;
  int n;
  struct node *list_string;
  const char *strangestring;

  strangestring = "it'sDIOHi_D03sG0 sleep(1u)";
  list_string = create("it'sDIOHi_D03sG0mPi_MyD0G_f00Dh3r?\n");
 
  garfield(&list_string, 'D');
  garfield(&list_string, '0');
  garfield(&list_string, 'G');
  garfield(&list_string, 's');
  for ( j = 0; j <= 3; ++j )
    nyan_cat(&list_string, 'c', c[j]);
  for ( k = 0; k <= 1; ++k )
    nyan_cat(&list_string, '4', *((unsigned int *)&a + k));
  for ( m = 0; m <= 0; ++m )
    nyan_cat(&list_string, 't', t[m]);
  for ( n = 0; n <= 0; ++n )
    nyan_cat(&list_string, 'S', s[n]);
  sylvester(&list_string, '\'', '{');
  sylvester(&list_string, '?', '}');
  puts("\nWork ended, here is the flag:");
    flag(list_string);
}