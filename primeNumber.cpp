#include<iostream>
using namespace std;
#include<vector>
int main(){
    vector<int> primes;
    int n,m;
    cout<<"Enter starting ";
    cin >> m;
    cout<<"and ending number: ";
    cin >> n;
    for(int i=m; i<=n; i++){
        if(i == 1 || i == 0){
            cout << i << " is not a prime number." << endl;
            continue;
        }
        int j;
        for(j=2; j<i; j++){
            if(i % j == 0){
                cout << i << " is not a prime number." << endl;
                break;
            }
        }
        if(j == i){
            cout << i << " is a prime number." << endl;
            primes.push_back(i);
        }
    }
    cout << "The prime numbers are: ";
    for(int i =0; i<primes.size();i++){
    cout<<"index="<<i<<"="<<primes[i]<<endl;
}
cout<<"length of vector="<<primes.size()<<endl;
int mid=primes.size()/2;
cout<<"sum of middle element="<<primes[mid]+primes[mid-1]<<endl;
    return 0;
}