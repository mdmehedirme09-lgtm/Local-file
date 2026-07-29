#include<stdio.h>
#include<string.h>

int main()
{
   char a[50];
   char b[50]=" ";
   scanf("%s",a);

   int k=strlen(a);
   int j=0;
   int flag=0;


   for(int i=k-1;i>=0;i--){
       b[j++]=a[i];
   }
   for(int i=0;i<k;i++){
    if(a[i]!=b[i]){
        printf("This is not palindrom\n");
      //  flag=0;
      //  break
        return 0;
    }
    else{
         flag=1;
    }
   }
   if(flag==1){
        printf("This is palindron\n");
   }

     return 0;
}

