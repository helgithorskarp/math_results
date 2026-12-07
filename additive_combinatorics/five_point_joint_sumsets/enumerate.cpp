#include <algorithm>
#include <array>
#include <bitset>
#include <charconv>
#include <cstdint>
#include <iostream>
#include <map>
#include <string_view>
#include <vector>

namespace {
constexpr int max_diameter = 128;
constexpr int max_degree = 4;
using PartialSums = std::array<std::vector<int>, max_degree + 1>;
using Profile = std::array<int, 3>;
using Witness = std::array<int, 4>;  // Diameter, then the three interior marks.

// Zero fills the unused slots, so a combination of positive marks of
// total multiplicity n appears in every degree from n to max_degree.
PartialSums prefix_sums(int a, int b, int c) {
    PartialSums sums;
    for (int i = 0; i <= max_degree; ++i) {
        for (int j = 0; i + j <= max_degree; ++j) {
            for (int k = 0; i + j + k <= max_degree; ++k) {
                for (int degree = i + j + k; degree <= max_degree; ++degree) {
                    sums[degree].push_back(i * a + j * b + k * c);
                }
            }
        }
    }
    for (auto& degree_sums : sums) {
        std::sort(degree_sums.begin(), degree_sums.end());
        degree_sums.erase(std::unique(degree_sums.begin(), degree_sums.end()),
                          degree_sums.end());
    }
    return sums;
}

int cardinality(const PartialSums& prefix, int degree, int diameter) {
    std::bitset<max_degree * max_diameter + 1> occupied;
    for (int copies = 0; copies <= degree; ++copies) {
        for (int subtotal : prefix[degree - copies]) {
            occupied.set(subtotal + copies * diameter);
        }
    }
    return static_cast<int>(occupied.count());
}
}  // namespace

int main(int argc, char* argv[]) {
    int bound = max_diameter;
    if (argc == 2) {
        const std::string_view input(argv[1]);
        const char* end = input.data() + input.size();
        const auto parsed = std::from_chars(input.data(), end, bound);
        if (parsed.ec != std::errc{} || parsed.ptr != end) {
            bound = 0;
        }
    }
    if (argc > 2 || bound < 4 || bound > max_diameter) {
        std::cerr << "usage: enumerate [diameter from 4 to 128]\n";
        return 2;
    }

    std::map<Profile, Witness> smallest;
    std::uint64_t visited = 0;
    for (int a = 1; a <= bound - 3; ++a) {
        for (int b = a + 1; b <= bound - 2; ++b) {
            for (int c = b + 1; c <= bound - 1; ++c) {
                const auto prefix = prefix_sums(a, b, c);
                for (int d = c + 1; d <= bound; ++d) {
                    const Profile profile{cardinality(prefix, 2, d),
                                          cardinality(prefix, 3, d),
                                          cardinality(prefix, 4, d)};
                    const Witness candidate{d, a, b, c};
                    const auto [known, inserted] = smallest.try_emplace(profile, candidate);
                    if (!inserted && candidate < known->second) {
                        known->second = candidate;
                    }
                    ++visited;
                }
            }
        }
    }

    const auto n = static_cast<std::uint64_t>(bound);
    const auto expected = n * (n - 1) * (n - 2) * (n - 3) / 24;
    if (visited != expected) {
        std::cerr << "incorrect number of sets visited\n";
        return 1;
    }

    std::cout << "h2,h3,h4,a1,a2,a3,diameter\n";
    for (const auto& [profile, witness] : smallest) {
        const auto [h2, h3, h4] = profile;
        const auto [d, a, b, c] = witness;
        std::cout << h2 << ',' << h3 << ',' << h4 << ','
                  << a << ',' << b << ',' << c << ',' << d << '\n';
    }
    std::cerr << "sets=" << visited << " triples=" << smallest.size() << '\n';
    return std::cout ? 0 : 1;
}
