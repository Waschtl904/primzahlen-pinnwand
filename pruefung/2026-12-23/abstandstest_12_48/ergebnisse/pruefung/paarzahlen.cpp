// C++17-Kontrollzählung der Paare (p,p+12) und (p,p+48) bei 10^10 < p <= 2*10^10.
// Kompilieren: c++ -O3 -std=c++17 paarzahlen.cpp -o paarzahlen
// Ausführen:   ./paarzahlen > paarzahlen.csv
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <vector>

using Zahl = std::int64_t;
constexpr Zahl L = 10000000000LL;
constexpr Zahl blockweite = L / 40;
constexpr Zahl chunk = 1 << 19; // Zahl ungerader Kandidaten pro Abschnitthälfte von 2*chunk
constexpr std::array<int, 2> abstand{12, 48};

std::vector<int> siebprimzahlen() {
    const int grenze = static_cast<int>(std::sqrt(2 * L + abstand.back())) + 1;
    std::vector<bool> prim(grenze + 1, true);
    for (int d = 2; d * d <= grenze; ++d) {
        if (prim[d])
            for (int k = d * d; k <= grenze; k += d)
                prim[k] = false;
    }
    std::vector<int> basis;
    for (int d = 3; d <= grenze; d += 2)
        if (prim[d]) basis.push_back(d);
    return basis;
}

int main() {
    const auto basis = siebprimzahlen();
    std::vector<std::uint8_t> prim(chunk + abstand.back() / 2);
    std::cout << "block,block_von_exklusiv,block_bis_inklusiv,h,paare\n";
    for (int block = 1; block <= 40; ++block) {
        const Zahl links = L + (block - 1) * blockweite;
        const Zahl rechts = links + blockweite;
        std::array<Zahl, 2> anzahl{};
        for (Zahl erste = links + 1; erste <= rechts; erste += 2 * chunk) {
            const int n = static_cast<int>(std::min(chunk, (rechts - erste) / 2 + 1));
            const int mit_rand = n + abstand.back() / 2;
            std::fill_n(prim.begin(), mit_rand, 1);
            for (const int d : basis) {
                // Abstand von 'erste' zum ersten ungeraden Vielfachen von d.
                int delta = (d - erste % d) % d;
                if (delta % 2) delta += d;
                for (int i = delta / 2; i < mit_rand; i += d)
                    prim[i] = 0;
            }
            // Nur die kleinere Zahl bestimmt den Block. Größere Partner können
            // in dessen rechten Rand fallen und bleiben dort für diesen Block sichtbar.
            for (int j = 0; j < 2; ++j) {
                Zahl treffer = 0;
                const int verschiebung = abstand[j] / 2;
                for (int i = 0; i < n; ++i)
                    treffer += prim[i] & prim[i + verschiebung];
                anzahl[j] += treffer;
            }
        }
        for (int j = 0; j < 2; ++j)
            std::cout << block << ',' << links << ',' << rechts << ',' << abstand[j]
                      << ',' << anzahl[j] << '\n';
        std::cout.flush();
    }
    return std::cout.good() ? 0 : 1;
}
