// Interactive incremental CaDiCaL wrapper for isomorphism-aware SAT enumeration.
// Protocol on stdin/stdout:
//   SOLVE                 -> prints "SAT v1 v2 ..." (true vars in [proj_start, proj_end])
//                            or "UNSAT"
//   BLOCK l1 l2 ...       -> adds clause (l1 OR l2 OR ... OR 0)
//   QUIT                  -> exits with code 0

#include <cadical.hpp>

#include <cstdlib>
#include <iostream>
#include <sstream>
#include <string>

int main(int argc, char** argv) {
    if (argc < 4) {
        std::cerr << "Usage: " << argv[0]
                  << " <cnf_path> <proj_start_var> <proj_end_var>\n";
        return 2;
    }
    const std::string cnf_path = argv[1];
    const int proj_start = std::atoi(argv[2]);
    const int proj_end = std::atoi(argv[3]);

    CaDiCaL::Solver solver;
    solver.set("quiet", 1);
    int vars = 0;
    const char* err = solver.read_dimacs(cnf_path.c_str(), vars);
    if (err) {
        std::cerr << "Error reading DIMACS: " << err << "\n";
        return 2;
    }

    std::string line;
    while (std::getline(std::cin, line)) {
        if (line.empty()) continue;
        std::istringstream iss(line);
        std::string cmd;
        iss >> cmd;
        if (cmd == "SOLVE") {
            int res = solver.solve();
            if (res == 20) {
                std::cout << "UNSAT" << std::endl;
            } else if (res == 10) {
                std::cout << "SAT";
                for (int v = proj_start; v <= proj_end; ++v) {
                    if (solver.val(v) > 0) {
                        std::cout << " " << v;
                    }
                }
                std::cout << std::endl;
            } else {
                std::cout << "ERR " << res << std::endl;
                return 3;
            }
        } else if (cmd == "BLOCK") {
            int lit = 0;
            while (iss >> lit) {
                solver.add(lit);
            }
            solver.add(0);
        } else if (cmd == "QUIT") {
            break;
        }
    }
    return 0;
}
