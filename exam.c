#include <stdio.h>

int main() {
    char ch='a';
    char a[100]="abcdefghaaa";
    int count=0;
    int i=0;
    while(a[i]!=0){
        if(a[i]==ch){
            count++;
        }
        i++;
    }
    printf("%d",count);

    return 0;
}
