cd /home/claude/toon; export PYTHONPATH=/home/claude/ates
for i in "$@"; do python3 cekim2.py /home/claude/ates/plan2.py /home/claude/ates/k $i > /tmp/kc_$i.log 2>&1; done
