#include<stdio.h>
#include<string.h>

int main()
{
    char a[100];
    char word[50];
    char large[50]=" ";
    scanf(" %[^\n]",a);
    int i,j=0;

    a[strcspn(a,"\n")]='\0';

    for(i=0;i<strlen(a);i++){
        if(a[i]!=' '&& a[i]!='\0'){
            word[j++]=a[i];
        }
        else{
            word[j]='\0';
            if(strlen(word)>strlen(large)){
                strcpy(large,word);
            }
            j=0;
        }



    }
    printf("Largest word-%s",large);
    return 0;
}

