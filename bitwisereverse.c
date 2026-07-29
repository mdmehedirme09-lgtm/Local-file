#include<stdio.h>

int rever(int n){
    if(n==0){
        return 0;
    }
    int reversed=0;
    while(n){
        reversed=(reversed<<1)|(n&1);
        n>>=1;
    }
    return reversed;
}
int main()
{
    int n;
    scanf("%d",&n);
    if(n<0){
        printf("Please enter a positive number\n");
    }
    printf("Reversed number-%d\n",rever(n));

    return 0;
}
