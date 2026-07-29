#include<bits/stdc++.h>
using namespace std;

int check_even(int a[],int n){
    int flag=0;
    for(int i=0;i<n;i++){
        if(a[i]%2==0){
            flag=1;
        }
    }
    return flag;
}
void make_operations(int a[],int n){
    for(int i=0;i<n;i++){
       
        a[i]=a[i]/2;
    
    }
    
}

int main(){
    int n;
    cin>>n;
    int a[n];
    for(int i=0;i<n;i++){
        cin>>a[i];
    }
    check_even(a,n);
    int count=0;
    if(check_even(a,n)==0){
        cout<<count;
        return 0;
    }
    while(check_even(a,n)==1){
        make_operations(a,n);
        count++;
    }
    cout<<count;
    return 0;
}