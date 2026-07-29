#include<stdio.h>

struct invent
{
    char *name[20];
    int number;
    float price;

};

int main()
{
    struct invent product[3],*ptr;
    for(ptr=product;ptr<product+3;ptr++){
        scanf("%s %d %f",&ptr->name,&ptr->number,&ptr->price);
    }
    ptr=product;
    while(ptr<product+3){
        printf("%-10s %-8d %-10f\n",ptr->name,ptr->number,ptr->price);
        ptr++;
    }

    return 0;
}
