#include<stdio.h>
int main()
{
    int a[3][4];
    int b[3][4];
    int r[3][4];
    int *p1;
    int *p2;
    int *p3;

    p1=&a[0][0];
    for(int i=0;i<12;i++){
            scanf("%d",p1+i);

    }
     p2=&b[0][0];
    for(int i=0;i<12;i++){
            scanf("%d",p2+i);

    }
    p1=&a[0][0];
    p2=&b[0][0];
    p3=&r[0][0];
     for(int i=0;i<12;i++){

        *(p3+i)=*(p2+i)+*(p1+i);
    }
        p3=&r[0][0];
    for(int i=0;i<12;i++){
    printf(" %d ",*(p3+i));
    if((i+1)%4==0){
        printf("\n");
    }
    }
    return 0;

}
