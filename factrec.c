#include<stdio.h>

int factt(int n){
    if(n==1){
        return 1;
    }
    return n*factt(n-1);
}

int main()
{
    int n;
    printf("Enter your number:\n");
    scanf("%d",&n);

    printf("%d",factt(n));

}
