#include<stdio.h>

int main()
{
    int a[10];
    for(int i=0;i<10;i++){
        scanf("%d",&a[i]);
    }
    int n;
    printf("Enter the number to find:\n");
    scanf("%d",&n);
    int high=9;
    int low=0;
    int mid=(high+low)/2;

    for(int i=0;i<10;i++){
        if(n>a[mid]){
            low=mid+1;
        }
        else if(n<a[mid]){
            high=mid-1;
        }
        else if(n==a[mid]){
            printf("The element is  found & it is the %dth element of the string:\n",mid);
            break;
        }
        else{
            printf("The number is not found:\n");
        }
    }


    return 0;
}
