#include<bits/stdc++.h>
using namespace std;  



int main(){
    int n;cin>>n;
    int a[n];
    int op=0;
    //flag=0
    for(int i=0;i<n;i++){
        cin>>a[i];
    }
    int flag;
    while (flag!=0){
        for(int i=0;i<n;i++){
            if(a[i]%2!=0){
                flag=0;
                break;
            }
        }
        for(int j=0;j<n;j++){
            a[j]=a[j]/2;
            op++;
            flag=1;
        }
        
    }
    printf("%d",op);
    return 0;
}