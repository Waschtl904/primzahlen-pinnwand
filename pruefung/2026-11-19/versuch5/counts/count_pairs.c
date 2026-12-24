/* Independent C sieve, own odd-index storage and 40-block attribution. */
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
int main(void) {
 const uint64_t low=1000000000ULL,high=2000000000ULL,bin=25000000ULL;
 const uint32_t segment=1u<<20; const int gaps[3]={18,24,30};
 uint32_t limit=(uint32_t)sqrt((double)(high+30))+2;
 unsigned char *small=calloc(limit+1,1),*bad=malloc(segment+15);
 uint32_t *primes=malloc((limit+1)*sizeof(uint32_t)),np=0;
 uint64_t counts[3][40]={{0}};
 for(uint32_t p=2;p<=limit;p++)if(!small[p]) {
  primes[np++]=p;for(uint64_t q=(uint64_t)p*p;q<=limit;q+=p)small[q]=1;
 }
 for(uint64_t start=low+1;start<high;start+=2ULL*segment) {
  uint64_t last=start+2ULL*segment-2;if(last>=high)last=high-1;
  uint32_t main_n=(uint32_t)((last-start)/2+1),len=main_n+15;
  memset(bad,0,len);uint64_t top=start+2ULL*(len-1);
  for(uint32_t j=1;j<np;j++) {
   uint64_t p=primes[j];if(p*p>top)break;
   uint64_t m=(start+p-1)/p*p;if(m<p*p)m=p*p;if(!(m&1))m+=p;
   for(uint64_t k=(m-start)/2;k<len;k+=p)bad[k]=1;
  }
  for(uint32_t i=0;i<main_n;i++)if(!bad[i]) {
   unsigned b=(unsigned)((start+2ULL*i-low-1)/bin);
   for(int h=0;h<3;h++)counts[h][b]+=!bad[i+gaps[h]/2];
  }
 }
 for(int h=0;h<3;h++)for(int b=0;b<40;b++)printf("%d %d %llu\n",gaps[h],b,(unsigned long long)counts[h][b]);
 free(small);free(bad);free(primes);return 0;
}
