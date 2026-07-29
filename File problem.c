#include<stdio.h>

int main()
{
    FILE *p1;
    char name[10];
    int n;
    double p;
    int q;
    double value;
    p1=fopen("INVENTORY","w");

    printf("Item name   Number  Price  Quantity\n");

    for(int i=0;i<3;i++){
       // printf("Enter the data for product-%d:\n",i+1);
        fscanf(stdin,"%s %d %lf %d",name,&n,&p,&q);
        fprintf(p1,"%s %d %lf %d\n",name,n,p,q);
    }
    fclose(p1);

    fprintf(stdout,"\n\n");

p1=fopen("INVENTORY","r");
printf("%-10s  %-10s %-10s %-10s %-10s\n","Item name","Number", "Price","Quantity", "Value");

    for(int i=0;i<3;i++){
       fscanf(p1,"%s %d %lf %d",name,&n,&p,&q);
       value=p*q;
        fprintf(stdout,"%-10s %-10d %-10.2lf %-10d %10.2lf\n",name,n,p,q,value);
    }


    return 0;
}
