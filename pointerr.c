#include<stdio.h>
#include<string.h>

int main()
{
   int a=8;
   int *p;
   p=&a;
   printf("%d\n",a);
   printf("%d\n",p);
   printf("%u\n",p);
   printf("%u\n",*p);
   *p=10;
    printf("%d\n",a);
   printf("%d\n",p);
   printf("%u\n",p);
   printf("%u\n",*p);


    return 0;
}
