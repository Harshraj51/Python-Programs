#include<iostream>
using namespace std;
int main(){
    int n,m;
    cout<<"Enter starting ";
    cin >> m;
    cout<<"and ending number: ";
    cin >> n;
    for(int i=m; i<=n; i++){
        for(int j=2; j<i; j++){
            if(j % i == 0){
                cout << i << " is not a prime number." << endl;
                break;
            }
            if(j == i ){
                cout << i << " is a prime number." << endl;
            }
        }


    }
}