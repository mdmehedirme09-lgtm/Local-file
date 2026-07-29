#include<stdio.h>

int main()
{
    int n=10;
    int x;
    int y;
    //x=n++;
    y= n++ - --n;
    //printf("%d\n",x);
   printf("%d\n",y);
   printf("%d\n",n);
    return 0;
}
