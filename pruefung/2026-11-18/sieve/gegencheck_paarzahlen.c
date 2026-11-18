/* Independent odd-only segmented sieve for 1e9 < p <= 2e9, h=12,36. */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define BLOCK (1u<<20)
int main(void){
 const uint64_t low=1000000000ULL, high=2000000000ULL;
 uint32_t limit=(uint32_t)sqrt((double)(high+36))+2;
 unsigned char *small=calloc(limit+1,1),*bad=malloc(BLOCK+18);
 uint32_t *primes=malloc((limit+1)*sizeof(uint32_t)), count=0;
 for(uint32_t p=2;p<=limit;p++)if(!small[p]){
  primes[count++]=p;
  for(uint64_t v=(uint64_t)p*p;v<=limit;v+=p)small[v]=1;
 }
 uint64_t nprime=0,n12=0,n36=0;
 for(uint64_t start=low+1;start<high;start+=2ULL*BLOCK){
  uint64_t last=start+2ULL*BLOCK-2;if(last>=high)last=high-1;
  uint32_t main_count=(uint32_t)((last-start)/2+1),len=main_count+18;
  memset(bad,0,len);
  uint64_t top=start+2ULL*(len-1);
  for(uint32_t j=1;j<count;j++){
   uint64_t p=primes[j];if(p*p>top)break;
   uint64_t m=(start+p-1)/p*p;if(m<p*p)m=p*p;if(!(m&1))m+=p;
   for(uint64_t k=(m-start)/2;k<len;k+=p)bad[k]=1;
  }
  for(uint32_t i=0;i<main_count;i++)if(!bad[i]){
   nprime++;n12+=!bad[i+6];n36+=!bad[i+18];
  }
 }
 printf("primes %llu\nh12 %llu\nh36 %llu\n",(unsigned long long)nprime,(unsigned long long)n12,(unsigned long long)n36);
 free(small);free(bad);free(primes);return 0;
}
