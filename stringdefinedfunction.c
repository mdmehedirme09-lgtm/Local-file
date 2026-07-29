#include<stdio.h>
#include<string.h>

int main()
{
    char a[50]="Bangladesh";
    char b[50]="Intheworld";
    printf("%s\n",a);
    printf("%s\n",b);
   // printf("%s\n",strcat(a,b));
   // printf("%s\n",strcat(b,a));
   // strcpy(b,a);
   // printf("%s\n",a);
    //printf("%s\n",b);
    //int x=strcmp(a,b);
     ////int y=strcmp(b,a);
    //printf("%d\n",x);
    strncpy(a,b,5);
   //strncat(a,b,5);
    printf("%s\n",a);

    return 0;
}

