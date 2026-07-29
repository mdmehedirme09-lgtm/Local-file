#include<stdio.h>
#include<string.h>

int main()
{
   char a[50];
   char b[50];

  int i=0,j=0;
  scanf("%s",a);
  scanf("%s",b);

   while(a[i]!='\0'){
    i++;
   }
   while(b[j]!='\0'){
    a[i]=b[j];
    i++;
    j++;
   }
   a[i]='\0';
   printf("%s",a);

     return 0;
}


