#include<stdio.h>
#include<math.h>

int isprime(int n,int i){
    if(n<=1){
        return 0;
    }
    if(n==2){
        return 1;
    }
    if(n%i==0){
        return 0;
    }
    if(i>sqrt(n)){
        return 1;
    }
    return isprime(n,i+1);
}

void printprime(int current,int limit){
    if(current>limit){
        return;
    }
    if(isprime(current,2)){
        printf("%d\n",current);
    }
    return printprime(current+1,limit);
}

int  main()
{
    int n;
    scanf("%d",&n);
    printprime(10,n);
    return 0;

}
