#include<stdio.h>

int main()
{
    FILE *p1,*p2,*p3;
    int n;
    p1=fopen("Data","w");

    if(p1==NULL){
        printf("Error opening data file\n");
        return 1;
    }
    printf("Enter your  Data\n");
    for(int i=0;i<100;i++){
        scanf("%d",&n);
        if(n==-1){
            break;
        }
           fprintf(p1,"%d\n",n);
    }
    fclose(p1);

    p1=fopen("Data","r");
    p2=fopen("Odd","w");
    p3=fopen("Even","w");

    while(fscanf(p1,"%d",&n)==1){
          if(n%2==0){
            fprintf(p3,"%d\n",n);
          }
          else{
           fprintf(p2,"%d\n",n);

        }
    }
    fclose(p1);
    fclose(p2);
    fclose(p3);

     p1=fopen("Data","r");
    p2=fopen("Odd","r");
    p3=fopen("Even","r");

    printf("The element store in Data file-\n");
    /*while(fscanf(p1,"%d",&n)==1){
        printf("%d\n",n);
    }
    */
    for(int i=0;i<5;i++){
        fscanf(p1,"%d",&n);
        fprintf(stdout,"%d\n",n);
    }
    printf("The element store in Odd file-\n");
    while(fscanf(p2,"%d",&n)==1){
        fprintf(stdout,"%d\n",n);
    }
    printf("The element store in Even file-\n");
    while(fscanf(p3,"%d",&n)==1){
        fprintf(stdout,"%d\n",n);
    }

    return 0;
}
