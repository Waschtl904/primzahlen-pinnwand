// Gegencheck zu den Blättern E7 und E9: zweites, eigenständiges Sieb (teilt keinen Code mit erkundung_rechnen.py).
// Zählt bis X: Primzahlen und Zwillingspaare je Rest mod 360, Paare (n, n+30/60/360/210) und wie oft zwei
// aufeinanderfolgende Primzahlen > 5 in derselben 30er-Spalte liegen. Zwischenstände bei 10^7, 10^9 und 10^11.
//
//   gcc -O2 -o gegencheck_nachlese gegencheck_nachlese.c -lm
//   ./gegencheck_nachlese 1e11 > gegencheck.txt        (ca. 11 Minuten auf einem Kern)
//
// Ergebnis vom 17.11.2026 bei 10^11, jeweils gleich dem gedruckten Wert:
//   pi(x) = 4118054813, Zwillingspaare = 224376048
//   Quadratspalten minus übrige Spalten (Blatt E7): -3353,7
//   Verhältnis zu den Zwillingspaaren, Abstand 30/60/360/210 (Blatt E9): 2,6665 / 2,6666 / 2,6666 / 3,1999
//   Zwillinge Rest 3 gegen Rest 1 mod 4: -17222; Spalte 17 gegen 11: -1420; 29 gegen 11: +3371; mod 360: -764,1
//   Wiederholung derselben 30er-Spalte: 3,57 % (10^7), 5,15 % (10^9), 6,27 % (10^11)
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <math.h>
#define SEG (1u<<23)
#define UEB 400
static uint8_t z[SEG+UEB+8];           /* z[i]=1: lo+i ist zusammengesetzt */
int main(int argc,char**argv){
  uint64_t X=(uint64_t)atof(argv[1]);
  uint64_t marken[3]={10000000ULL,1000000000ULL,100000000000ULL};
  uint32_t w=(uint32_t)sqrt((double)X+UEB)+2;
  uint8_t*kl=calloc(w+1,1); uint32_t*bp=malloc(sizeof(uint32_t)*(w/2+10)); int nb=0;
  for(uint32_t i=2;i<=w;i++){ if(!kl[i]){bp[nb++]=i; for(uint64_t j=(uint64_t)i*i;j<=w;j+=i)kl[j]=1;} }
  static uint64_t pr[360],zw[360]; uint64_t paar[4]={0,0,0,0}; int d[4]={30,60,360,210};
  uint64_t gleich=0,folge=0,npr=0,nzw=0; int vor=-1; int m=0;
  for(uint64_t lo=0; lo<=X; lo+=SEG){
    uint64_t hi=lo+SEG+UEB; memset(z,0,sizeof z);
    if(lo==0){z[0]=z[1]=1;}
    for(int k=0;k<nb;k++){ uint64_t p=bp[k]; if(p*p>=hi)break; uint64_t s=(lo+p-1)/p*p; if(s<p*p)s=p*p; for(uint64_t j=s-lo;j<SEG+UEB;j+=p)z[j]=1; }
    for(uint32_t i=0;i<SEG;i++){
      uint64_t n=lo+i; if(n>X) break;
      while(m<3 && n>marken[m]){ /* Zwischenstand ausgeben, bevor n > Marke gezählt wird */
        printf("STAND %llu pr %llu zw %llu gleich %llu folge %llu paare %llu %llu %llu %llu\n",(unsigned long long)marken[m],(unsigned long long)npr,(unsigned long long)nzw,(unsigned long long)gleich,(unsigned long long)folge,(unsigned long long)paar[0],(unsigned long long)paar[1],(unsigned long long)paar[2],(unsigned long long)paar[3]);
        printf("PR"); for(int r=0;r<360;r++)printf(" %llu",(unsigned long long)pr[r]); printf("\nZW"); for(int r=0;r<360;r++)printf(" %llu",(unsigned long long)zw[r]); printf("\n"); fflush(stdout); m++; }
      if(z[i])continue;
      npr++; pr[n%360]++;
      if(n>5){ int r=n%30; if(vor>=0){folge++; if(r==vor)gleich++;} vor=r; }
      if(!z[i+2]){nzw++; zw[n%360]++;}
      for(int k=0;k<4;k++) if(!z[i+d[k]])paar[k]++;
    }
  }
  while(m<3 && X>=marken[m]){
    printf("STAND %llu pr %llu zw %llu gleich %llu folge %llu paare %llu %llu %llu %llu\n",(unsigned long long)marken[m],(unsigned long long)npr,(unsigned long long)nzw,(unsigned long long)gleich,(unsigned long long)folge,(unsigned long long)paar[0],(unsigned long long)paar[1],(unsigned long long)paar[2],(unsigned long long)paar[3]);
    printf("PR"); for(int r=0;r<360;r++)printf(" %llu",(unsigned long long)pr[r]); printf("\nZW"); for(int r=0;r<360;r++)printf(" %llu",(unsigned long long)zw[r]); printf("\n"); m++; }
  return 0;
}
