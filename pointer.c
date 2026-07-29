#include<stdio.h>
#include<string.h>


int main()
{
    char s[1000];
    fprintf(stdout,"Enter the string:\n");
    fgets(s,sizeof(s),stdin);
    s[strcspn(s, "\n")] = '\0';
    int n=strlen(s);
    char r[1000];

    char *ptr;
    char *c;
    int i=0;
    //Removing Duplicate
    for(ptr=s;ptr<s+n;ptr++){
        char temp=*ptr;
        int flag=0;
        for(c=s;c<s+n;c++){
                if(c==ptr){
                    continue;
                }
            if(*c==temp){
                    flag=1;
               break;
            }

        }
        if(flag!=1){
            r[i]=*ptr;
            i++;
        }
    }
    r[i]='\0';


    printf("%s\n",r);




    return 0;
}

