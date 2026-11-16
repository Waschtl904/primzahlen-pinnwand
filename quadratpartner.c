/*
 * quadratpartner.c – Zählwerk für Versuch 2 der Primzahlen-Pinnwand
 *
 * Siebt die ungeraden Zahlen abschnittsweise und sortiert für die Abstände h = 2, 4, 6
 *   (A_h) jedes Primzahlpaar (p, p+h) nach dem Muster der größeren Zahl p+h,
 *   (B_h) jedes Primzahlpaar (p, p+h) nach dem Muster der kleineren Zahl p,
 *   (C)   jede Primzahl p nach ihrem eigenen Muster (Eichung an Bekanntem).
 * h = 2: Zwillinge, h = 4: Cousins, h = 6: Sechser-Paare (dazwischen darf eine Primzahl liegen).
 *
 * Das "Muster" einer ungeraden Zahl n ist:
 *   - ihr Rest mod 8 (4 Möglichkeiten) und
 *   - für jede der 21 Primzahlen l = 5, 7, 11, ..., 83 die Auskunft,
 *     ob n mod l ein Quadratrest ist oder nicht (Legendre-Symbol).
 * Das ergibt 4 * 2^21 Fächer. Aus den Fachzählungen berechnet
 * quadratpartner_auswerten.py später alle Charaktersummen auf einmal.
 *
 * Aufruf:  ./quadratpartner AUSGABEORDNER  g0 g1 g2 ...
 *   Für jedes Intervall (g_i, g_{i+1}] entsteht die Datei
 *   AUSGABEORDNER/faecher_<g_{i+1}>.bin  (sieben Felder zu je 2^23 uint32,
 *   Reihenfolge A_2, B_2, C, A_4, B_4, A_6, B_6)
 *   und eine Zeile in AUSGABEORDNER/zaehlung_<g0>.txt
 *   (untere Grenze, obere Grenze, Primzahlen, Paare mit h = 2, 4, 6).
 *   Alle Grenzen müssen gerade sein. Ein Paar zählt zu dem Intervall,
 *   in dem seine kleinere Zahl p liegt.
 *
 * Übersetzen:  gcc -O2 -o quadratpartner quadratpartner.c -lm
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>

#define K 21
#define FAECHER (1u << (K + 2))
#define SEG (1u << 19)                 /* ungerade Zahlen je Abschnitt */
#define NGRUPPEN 6

static const int L[K] = {5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83};
/* Gruppen von Primzahlen, deren Produkt als Tabellenindex dient */
static const int GRUPPE_VON[NGRUPPEN] = {0, 5, 9, 12, 15, 18};
static const int GRUPPE_BIS[NGRUPPEN] = {5, 9, 12, 15, 18, 21};

static uint32_t modul[NGRUPPEN];
static uint32_t *tafel[NGRUPPEN];
#define NFELDER 7
static uint32_t *fach[NFELDER];              /* A_2, B_2, C, A_4, B_4, A_6, B_6 */
static const int FELD_A[3] = {0, 3, 5}, FELD_B[3] = {1, 4, 6};

static void tafeln_bauen(void) {
    for (int g = 0; g < NGRUPPEN; g++) {
        uint32_t m = 1;
        for (int j = GRUPPE_VON[g]; j < GRUPPE_BIS[g]; j++) m *= (uint32_t)L[j];
        modul[g] = m;
        tafel[g] = calloc(m, sizeof(uint32_t));
        for (int j = GRUPPE_VON[g]; j < GRUPPE_BIS[g]; j++) {
            int l = L[j];
            char *rest = calloc(l, 1);
            for (int a = 1; a < l; a++) rest[(a * a) % l] = 1;      /* Quadratreste */
            for (uint32_t r = 0; r < m; r++)
                if (!rest[r % l]) tafel[g][r] |= 1u << (j + 2);     /* Bit gesetzt = kein Quadratrest */
            free(rest);
        }
    }
}

int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "Aufruf: %s ORDNER g0 g1 [g2 ...]\n", argv[0]); return 1; }
    const char *ordner = argv[1];
    int ng = argc - 2;
    uint64_t *grenze = malloc(ng * sizeof(uint64_t));
    for (int i = 0; i < ng; i++) {
        grenze[i] = (uint64_t)strtod(argv[i + 2], NULL);
        if (grenze[i] & 1) { fprintf(stderr, "Grenzen müssen gerade sein\n"); return 1; }
        if (i && grenze[i] <= grenze[i - 1]) { fprintf(stderr, "Grenzen müssen wachsen\n"); return 1; }
    }
    tafeln_bauen();
    for (int k = 0; k < NFELDER; k++) fach[k] = malloc(FAECHER * sizeof(uint32_t));

    /* Siebprimzahlen bis Wurzel(größte Grenze + 2) */
    uint32_t wurzel = (uint32_t)sqrt((double)grenze[ng - 1] + 6.0) + 2;
    char *klein = calloc(wurzel + 1, 1);
    uint32_t np = 0;
    for (uint32_t i = 2; (uint64_t)i * i <= wurzel; i++)
        if (!klein[i]) for (uint32_t j = i * i; j <= wurzel; j += i) klein[j] = 1;
    for (uint32_t i = 3; i <= wurzel; i += 2) if (!klein[i]) np++;
    uint32_t *sp = malloc(np * sizeof(uint32_t)), *nxt = malloc(np * sizeof(uint32_t));
    np = 0;
    for (uint32_t i = 3; i <= wurzel; i += 2) if (!klein[i]) sp[np++] = i;
    free(klein);

    unsigned char *sieb = malloc(SEG + 8);
    char name[1024];
    snprintf(name, sizeof name, "%s/zaehlung_%llu.txt", ordner, (unsigned long long)grenze[0]);
    FILE *protokoll = fopen(name, "w");
    if (!protokoll) { perror(name); return 1; }

    for (int iv = 0; iv + 1 < ng; iv++) {
        uint64_t lo = grenze[iv], hi = grenze[iv + 1];
        for (int k = 0; k < NFELDER; k++) memset(fach[k], 0, FAECHER * sizeof(uint32_t));
        uint64_t nprim = 0, npaar[3] = {0, 0, 0};
        uint32_t aktiv = 0;
        /* Gedächtnis für die drei vorigen ungeraden Zahlen n-2, n-4, n-6 */
        int vor_prim[3] = {0, 0, 0}; uint32_t vor_muster[3] = {0, 0, 0};
        /* zu prüfen: ungerade n von lo+1 bis hi+5 (über hi hinaus nur als größere Zahl eines Paares) */
        for (uint64_t anfang = lo + 1; anfang <= hi + 5; anfang += 2ull * SEG) {
            uint64_t ende = anfang + 2ull * SEG - 2;            /* letzte ungerade Zahl des Abschnitts */
            if (ende > hi + 5) ende = hi + 5;
            uint32_t n_seg = (uint32_t)((ende - anfang) / 2 + 1);
            memset(sieb, 0, SEG + 8);
            if (anfang == 1) sieb[0] = 1;                        /* die 1 ist keine Primzahl */
            for (uint32_t j = 0; j < np; j++) {
                uint64_t p = sp[j];
                if (p * p > ende) break;
                if (j >= aktiv) {                                /* Primzahl wird erstmals gebraucht */
                    uint64_t m = p * p;
                    if (m < anfang) { m = ((anfang + p - 1) / p) * p; if (!(m & 1)) m += p; }
                    nxt[j] = (uint32_t)((m - anfang) / 2);
                    aktiv = j + 1;
                }
                uint32_t k = nxt[j];
                for (; k < SEG; k += (uint32_t)p) sieb[k] = 1;
                nxt[j] = k - SEG;
            }
            uint32_t bm[NGRUPPEN];
            for (int g = 0; g < NGRUPPEN; g++) bm[g] = (uint32_t)(anfang % modul[g]);
            uint32_t b8 = (uint32_t)(anfang & 7);
            for (uint32_t i = 0; i < n_seg; i++) {
                uint32_t muster = 0;
                int prim = !sieb[i];
                if (prim) {
                    uint64_t n = anfang + 2ull * i;
                    uint32_t off = 2 * i;
                    muster = ((b8 + off) & 7) >> 1;
                    for (int g = 0; g < NGRUPPEN; g++) muster |= tafel[g][(bm[g] + off) % modul[g]];
                    if (n < hi) {
                        nprim++;
                        if (n > 100) fach[2][muster]++;
                    }
                    for (int k = 0; k < 3; k++) {                /* Paar (n-h, n) mit h = 2k+2 */
                        uint64_t h = 2 * k + 2;
                        if (vor_prim[k] && n >= lo + 1 + h && n - h < hi) {
                            npaar[k]++;
                            if (n - h > 100) { fach[FELD_A[k]][muster]++; fach[FELD_B[k]][vor_muster[k]]++; }
                        }
                    }
                }
                vor_prim[2] = vor_prim[1]; vor_muster[2] = vor_muster[1];
                vor_prim[1] = vor_prim[0]; vor_muster[1] = vor_muster[0];
                vor_prim[0] = prim; vor_muster[0] = muster;
            }
        }
        if (lo == 0) nprim++;                                    /* die 2 */
        snprintf(name, sizeof name, "%s/faecher_%llu.bin", ordner, (unsigned long long)hi);
        FILE *f = fopen(name, "wb");
        if (!f) { perror(name); return 1; }
        for (int k = 0; k < NFELDER; k++) fwrite(fach[k], sizeof(uint32_t), FAECHER, f);
        fclose(f);
        fprintf(protokoll, "%llu %llu %llu %llu %llu %llu\n", (unsigned long long)lo, (unsigned long long)hi,
                (unsigned long long)nprim, (unsigned long long)npaar[0], (unsigned long long)npaar[1],
                (unsigned long long)npaar[2]);
        fflush(protokoll);
    }
    fclose(protokoll);
    return 0;
}
