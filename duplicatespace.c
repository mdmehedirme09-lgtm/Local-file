#include<stdio.h>
#include<string.h>

int main()
{
   char a[50];
   char b[100];

  int i=0;
  int j=0;
 fgets(a,sizeof(a),stdin);
 // scanf("%s",b);

   while(a[i]!='\0'){
    if(a[i]==' '){
        b[j]=' ';
        j++;
        b[j]=' ';
        j++;
    }
    else{
        b[j]=a[i];
        j++;
    }
    i++;
   }
   b[j]='\0';
   printf("%s",b);


     return 0;
}



