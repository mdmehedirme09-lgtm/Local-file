
#include<stdio.h>
#include<math.h>

void prime(int n)
{
   int flag;
    if(n==1){
        flag=0;
    }
    if(n==2){
        flag=1;
    }

    for(int i=2;i<=sqrt(n);i++){
            if(n%i==0){
                     flag=0;
                break;
            }
           else{
             flag=1;
           }

    }
    if(flag==1){
        printf("%d\n",n);
    }

}


int main()
{
    int n;
    printf("Enter your last number:\n");
    scanf("%d",&n);

    for(int i=1;i<=100;i++){
        prime(i);
    }

    return 0;
}
