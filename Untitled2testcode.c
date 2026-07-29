#include<stdio.h>

int main()
{
    char x;
    x=100;
    printf("%d\n",x);
    printf("%c\n",x);
    int y;
    y=125;
    printf("%d\n",y);
    printf("%c\n",y);

    int a;
    a=100;
    printf("%d\n",10+ a++);
    printf("%d\n",10+ ++a);

    int p=5,q=10,r=10;
    p=q==r;
    printf("%d",p);

    return 0;
}
