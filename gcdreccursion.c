#include<stdio.h>

int GCD(int a,int b,int i){
 if(a%i==0 && b%i==0){
    return i;
 }
 if(i==1){
    return 1;
 }
 return GCD(a,b,i-1);
}


int main()
{
    int a,b;
    int temp;
    scanf("%d %d",&a,&b);
    if(a<b){
        temp=a;
       printf("%d",GCD(b,a,temp));
    }
    else{
        temp=b;
         printf("%d",GCD(a,b,temp));
    }


    return 0;
}
