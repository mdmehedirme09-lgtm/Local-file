#include <iostream>
#include <vector>
#include <climits>
using namespace std;

int main(){
int t;
cin >> t;
for(int i=0;i<t;i++){
    int n;
    cin >> n;
    vector<int> a(n);
    for(int j = 0; j < n; j++){
        cin >> a[j];
    }
    //smallest sum of pairs
    int min_sum=INT_MAX;
    for(int j=0;j<n-1;j++){
    for(int k=j+1;k<n;k++){
        int sum=a[j]+a[k]+k-j;
        if(sum<min_sum){
        min_sum=sum;
        }
    }
    }    cout<<min_sum<<endl;
}
return 0;
}