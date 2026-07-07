#include<iostream>
#include<vector>
using namespace std;
int main(){
    vector<int> primes;
    for(int i =0; i<=5; i++){
        primes.push_back(i);
    }
    cout<<"size of vector";
    cout<<primes.size();
    cout << "The prime numbers are: ";

    for (int i = 0; i <=5; i++)
    {
      cout<<primes[i];
    }
    
}