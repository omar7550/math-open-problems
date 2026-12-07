#!/bin/bash
# re-runs the bundle's own programs in a scratch copy (not an independent check)
export PATH=/opt/homebrew/bin:$PATH
cd "$(dirname "$0")/.."
rm -rf bundle_rerun && cp -R bundle bundle_rerun && cd bundle_rerun
for s in step2_gram_graphs_n19.py verify_step2_independent.py verify_cotree_geng.py step4_lift_n19.py step4_class6_sat_drat.py verify_all_certs.py; do
  echo "### $s"; ( time python3 src/$s ) > ../work/rerun/$s.log 2>&1; echo "exit $?"
done
clang++ -O3 -std=c++17 -DMAXN=64 -I/opt/homebrew/include src/step3a_cliques_n19.cpp /opt/homebrew/lib/libnauty1.a -o ../work/rerun/step3a 2>/dev/null; echo "### step3a"; ../work/rerun/step3a > ../work/rerun/step3a.log 2>&1; echo "exit $?"
clang++ -O3 -std=c++17 -DMAXN=64 -I/opt/homebrew/include src/step3b_classify_projections_n19.cpp /opt/homebrew/lib/libnauty1.a -o ../work/rerun/step3b_classify 2>/dev/null; echo "### step3b_classify"; ../work/rerun/step3b_classify > ../work/rerun/step3b_classify.log 2>&1; echo "exit $?"
echo "### diff of regenerated out/ and certs/ against the archived copies"
diff -rq ../bundle/out out; diff -rq ../bundle/certs certs
echo RERUN-DONE
