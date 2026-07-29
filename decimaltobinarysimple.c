#include<stdio.h>
#include<math.h>

int main()
{
    int a;
    int num=0;
    int r;
    int i=0;
    scanf("%d",&a);

    while(a!=0){
         r=a%2;
         num+=r*pow(10,i);
         a=a/2;
         i++;

    }
    printf("%d",num);
    return 0;
}
