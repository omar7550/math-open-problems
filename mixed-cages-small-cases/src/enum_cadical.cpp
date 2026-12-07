// Incremental SAT model enumerator using libcadical.
// Reads a DIMACS CNF file and a range [first_var, last_var] of projection
// variables (typically all S(u, v) step variables). Repeatedly solves, outputs
// one line per model containing the true projection variables, and adds a
// blocking clause until UNSAT (or max_models reached).

#include <cadical.hpp>

#include <cstdlib>
#include <fstream>
#include <iostream>
#include <sstream>
#include <string>
#include <vector>

int main(int argc, char** argv) {
    if (argc < 4) {
        std::cerr << "Usage: " << argv[0]
                  << " <cnf_path> <proj_start_var> <proj_end_var> [max_models]\n";
        return 2;
    }
    const std::string cnf_path = argv[1];
    const int proj_start = std::atoi(argv[2]);
    const int proj_end = std::atoi(argv[3]);
    const long long max_models = (argc >= 5) ? std::atoll(argv[4]) : 1000000LL;

    CaDiCaL::Solver solver;
    int vars = 0;
    const char* err = solver.read_dimacs(cnf_path.c_str(), vars);
    if (err) {
        std::cerr << "Error reading DIMACS: " << err << "\n";
        return 2;
    }

    long long count = 0;
    bool exhausted = false;
    while (count < max_models) {
        int res = solver.solve();
        if (res == 20) {
            exhausted = true;
            break;
        }
        if (res != 10) {
            std::cerr << "Unexpected CaDiCaL return code: " << res << "\n";
            return 3;
        }
        count++;
        if (count % 100 == 0) {
            std::cerr << "[enum_cadical] found " << count << " models..." << std::endl;
        }
        std::vector<int> block;
        block.reserve(proj_end - proj_start + 1);
        std::cout << "M";
        for (int v = proj_start; v <= proj_end; ++v) {
            int val = solver.val(v);
            if (val > 0) {
                std::cout << " " << v;
                block.push_back(-v);
            } else {
                block.push_back(v);
            }
        }
        std::cout << "\n";
        for (int lit : block) {
            solver.add(lit);
        }
        solver.add(0);
    }
    std::cout << "DONE count=" << count << " exhausted=" << (exhausted ? 1 : 0) << "\n";
    return 0;
}
