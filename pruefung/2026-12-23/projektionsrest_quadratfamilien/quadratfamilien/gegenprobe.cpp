// Unabhaengiges Sieb mit allen ganzen Zahlen und einem 8-Bit-Muster je Endpunkt.
// Aufruf: g++ -O3 -std=c++17 gegenprobe.cpp -o sieb && ./sieb > kontrolle.csv
#include <iostream>
#include <cstdint>
#include <algorithm>
#include <vector>
using namespace std;
int main(){
    const int L=1000000000,U=2000000000,H=2592,S=500000;
    const int g[3]={6,12,18},f[8]={1,4,9,16,36,64,81,144};
    long long C[3][2][256]={};
    vector<bool> composite(45001);
    vector<int> primes;
    for(int p=2;p<=45000;p++)if(!composite[p]){
        primes.push_back(p);
        for(int k=p*p;k<=45000;k+=p)composite[k]=true;
    }
    vector<unsigned char> yes(S+2*H);
    for(int A=L+1;A<=U+H;A+=S){
        int start=A-H;
        fill(yes.begin(),yes.end(),1);
        for(int p:primes){
            for(int k=(p-start%p)%p;k<S+2*H;k+=p)yes[k]=0;
        }
        int stop=min(A+S,U+H+1);
        for(int n=A;n<stop;n++)if(yes[n-start]){
            const auto* q=yes.data()+(n-start);
            for(int i=0;i<3;i++){
                int up=0,down=0;
                for(int j=0;j<8;j++){
                    int h=g[i]*f[j];
                    up |= (q[-h] & (n-h>L) & (n-h<=U))<<j;
                    down |= (q[h] & (n<=U))<<j;
                }
                C[i][0][up]++; C[i][1][down]++;
            }
        }
    }
    cout<<"i,seite,j,k,anzahl\n";
    for(int i=0;i<3;i++)for(int s=0;s<2;s++)for(int j=0;j<8;j++)for(int k=j;k<8;k++){
        long long n=0;
        for(int m=0;m<256;m++)if((m&(1<<j))&&(m&(1<<k)))n+=C[i][s][m];
        cout<<i<<','<<s<<','<<j<<','<<k<<','<<n<<'\n';
    }
}
