#include<iostream>
using namespace std;

int main() {
  int n;
  cin>>n;
  int a[n];
  for(int i=0;i<n;i++){
    cin>>a[i];
  }
    //lucky array
    int min=a[0];
    int count=0;
    for(int i=1;i<n;i++){
        if(a[i]<min){
            min=a[i];
        }
    }
    for(int i=0;i<n;i++){
        if(a[i]==min){
            count++;
        }
    }
    cout<<count;
  return 0;
}