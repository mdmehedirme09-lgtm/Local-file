#include<stdio.h>

int main()
{
    int a=5,b=10,c=-6;
    int  x=a>b && a<-6;
    int y=a<b && a>c;
    int z=a==c || b>a;
    int p=b>15&&c<0||a>0;
    int q=(a/2==0&&b/2!=0)||c<0;

    printf("%d\n",x);
    printf("%d\n",y);
    printf("%d\n",z);
    printf("%d\n",p);
        printf("%d",q);



    return 0;
}
