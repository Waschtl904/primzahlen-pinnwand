/*
 * gegencheck_paare.c – zweites, eigenes Sieb für die Paare von Versuch 2
 *
 * Zählt in einem Abschnitt (lo, hi] die Primzahlpaare (p, p+h) mit h = 2, 4, 6 und bildet für eine Auswahl
 * von Mustern die Zeichensummen der größeren und der kleineren Zahl. Ein Paar gehört zu dem Abschnitt, in
 * dem seine kleinere Zahl p liegt.
 *
 * Unabhängig von quadratpartner.c: keine Fächer, keine Walsh-Hadamard-Transformation. Jedes Muster wird als
 * Kronecker-Symbol (d/n) direkt aus einer Tafel der Periode 8m gelesen; die Tafel entsteht aus dem
 * Jacobi-Symbol, nicht aus Quadratrest-Listen. Verglichen wird in gegencheck_paare.py.
 *
 * Muster: d = psi * Produkt der l*, psi aus -4, 8, -8, l* = l für l = 1 mod 4 und -l sonst.
 *   m = 1, 35, 4301 = 11*17*23 und 6557 = 79*83 mit allen drei psi,
 *   dazu jede der 21 Primzahlen 5 ... 83 einzeln mit einem psi (reihum).
 *
 * Aufruf:  ./gegencheck_paare lo hi      (beide gerade, lo >= 100)
 * Ausgabe: Zeilen "N h Anzahl" und "S h psi m Summe_groessere Summe_kleinere"
 * Übersetzen:  gcc -O2 -o gegencheck_paare gegencheck_paare.c -lm
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>

#define SEG (1u << 18)                 /* ungerade Zahlen je Abschnitt */
#define NC_MAX 64

static const int L[21] = {5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83};
static const int PSI[3] = {-4, 8, -8};
/* Gruppen von Primzahlen: n wird einmal je Gruppe reduziert, danach rechnen 32-Bit-Reste */
static const uint32_t GRUPPE[5] = {8u * 5 * 7 * 11 * 13 * 17 * 19 * 23, 8u * 29 * 31 * 37 * 41 * 43, 8u * 47 * 53 * 59 * 61,
                                   8u * 67 * 71 * 73, 8u * 79 * 83};

static int nc;
static int c_psi[NC_MAX], c_gruppe[NC_MAX];
static uint32_t c_m[NC_MAX], c_periode[NC_MAX];
static int8_t *c_tafel[NC_MAX];

/* Kronecker-Symbol (d/n) für ungerades n > 0 über das Jacobi-Symbol */
static int kronecker(int64_t d, int64_t n) {
    int64_t a = d % n;
    if (a < 0) a += n;
    int e = 1;
    while (a) {
        while ((a & 1) == 0) {
            a >>= 1;
            if ((n & 7) == 3 || (n & 7) == 5) e = -e;
        }
        int64_t t = a; a = n; n = t;
        if ((a & 3) == 3 && (n & 3) == 3) e = -e;
        a %= n;
    }
    return n == 1 ? e : 0;
}

static void muster(int psi, uint32_t m) {
    int64_t d = psi;
    for (int j = 0; j < 21; j++)
        if (m % (uint32_t)L[j] == 0) d *= (L[j] % 4 == 1) ? L[j] : -L[j];
    int g = -1;
    for (int k = 0; k < 5; k++)
        if (GRUPPE[k] % (8 * m) == 0) { g = k; break; }
    if (g < 0) { fprintf(stderr, "m = %u passt in keine Gruppe\n", m); exit(1); }
    c_psi[nc] = psi; c_m[nc] = m; c_gruppe[nc] = g; c_periode[nc] = 8 * m;
    c_tafel[nc] = malloc(8 * m);
    for (uint32_t r = 0; r < 8 * m; r++) c_tafel[nc][r] = (r & 1) ? (int8_t)kronecker(d, (int64_t)r + 8 * (int64_t)m) : 0;
    nc++;
}

static void zeichen(uint64_t n, int8_t *z) {
    uint32_t rest[5];
    for (int k = 0; k < 5; k++) rest[k] = (uint32_t)(n % GRUPPE[k]);
    for (int c = 0; c < nc; c++) z[c] = c_tafel[c][rest[c_gruppe[c]] % c_periode[c]];
}

int main(int argc, char **argv) {
    if (argc != 3) { fprintf(stderr, "Aufruf: %s lo hi\n", argv[0]); return 1; }
    uint64_t lo = (uint64_t)strtod(argv[1], NULL), hi = (uint64_t)strtod(argv[2], NULL);
    if ((lo & 1) || (hi & 1) || lo < 100 || hi <= lo) { fprintf(stderr, "lo und hi gerade, 100 <= lo < hi\n"); return 1; }

    for (int i = 0; i < 3; i++) muster(PSI[i], 1);
    for (int i = 0; i < 3; i++) muster(PSI[i], 35);
    for (int i = 0; i < 3; i++) muster(PSI[i], 4301);
    for (int i = 0; i < 3; i++) muster(PSI[i], 6557);
    for (int j = 0; j < 21; j++) muster(PSI[j % 3], (uint32_t)L[j]);

    /* Siebprimzahlen bis zur Wurzel der größten geprüften Zahl hi + 5 */
    uint32_t w = (uint32_t)sqrt((double)hi + 6.0) + 2;
    uint8_t *zus = calloc(w + 1, 1);
    for (uint32_t i = 3; (uint64_t)i * i <= w; i += 2)
        if (!zus[i]) for (uint32_t j = i * i; j <= w; j += 2 * i) zus[j] = 1;
    uint32_t np = 0;
    for (uint32_t i = 3; i <= w; i += 2) if (!zus[i]) np++;
    uint32_t *pr = malloc(np * sizeof *pr);
    uint64_t *naechste = malloc(np * sizeof *naechste);      /* Index (in ungeraden Zahlen ab erste) des nächsten Vielfachen */
    np = 0;
    uint64_t erste = lo + 1, letzte = hi + 5;                 /* ungerade Zahlen erste ... letzte */
    uint64_t anzahl = (letzte - erste) / 2 + 1;
    for (uint32_t i = 3; i <= w; i += 2) {
        if (zus[i]) continue;
        uint64_t p = i, v = p * p;
        if (v < erste) { v = (erste + p - 1) / p * p; if (!(v & 1)) v += p; }
        pr[np] = i; naechste[np] = (v - erste) / 2; np++;
    }
    free(zus);

    uint8_t *sieb = malloc(SEG);
    int64_t sum_gross[3][NC_MAX], sum_klein[3][NC_MAX];
    memset(sum_gross, 0, sizeof sum_gross); memset(sum_klein, 0, sizeof sum_klein);
    uint64_t paare[3] = {0, 0, 0};
    /* Ringspeicher für die laufende und die drei vorigen ungeraden Zahlen */
    struct { int prim, hat; int8_t z[NC_MAX]; } ring[4];
    memset(ring, 0, sizeof ring);

    for (uint64_t basis = 0; basis < anzahl; basis += SEG) {
        uint64_t laenge = anzahl - basis < SEG ? anzahl - basis : SEG;
        memset(sieb, 0, SEG);
        for (uint32_t j = 0; j < np; j++) {
            uint64_t k = naechste[j];
            if (k >= basis + laenge) continue;
            uint32_t p = pr[j], i = (uint32_t)(k - basis);
            for (; i < laenge; i += p) sieb[i] = 1;
            naechste[j] = basis + i;
        }
        for (uint32_t i = 0; i < laenge; i++) {
            uint64_t t = basis + i;
            int ich = (int)(t & 3);
            ring[ich].prim = !sieb[i]; ring[ich].hat = 0;
            if (!ring[ich].prim) continue;
            uint64_t n = erste + 2 * t;
            for (int k = 0; k < 3; k++) {
                uint64_t h = 2 * k + 2;
                int er = (int)((t + 3 - k) & 3);                               /* Platz der Zahl n - h */
                if (t < (uint64_t)k + 1 || !ring[er].prim || n - h <= lo || n - h > hi) continue;   /* kleinere Zahl in (lo, hi] */
                if (!ring[ich].hat) { zeichen(n, ring[ich].z); ring[ich].hat = 1; }
                if (!ring[er].hat) { zeichen(n - h, ring[er].z); ring[er].hat = 1; }
                paare[k]++;
                for (int c = 0; c < nc; c++) { sum_gross[k][c] += ring[ich].z[c]; sum_klein[k][c] += ring[er].z[c]; }
            }
        }
    }
    for (int k = 0; k < 3; k++) printf("N %d %llu\n", 2 * k + 2, (unsigned long long)paare[k]);
    for (int k = 0; k < 3; k++)
        for (int c = 0; c < nc; c++)
            printf("S %d %d %u %lld %lld\n", 2 * k + 2, c_psi[c], c_m[c], (long long)sum_gross[k][c], (long long)sum_klein[k][c]);
    return 0;
}
