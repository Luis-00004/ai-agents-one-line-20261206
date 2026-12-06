import os

LINE = r"AI agents earn more by 2027: they don't just work for humans, they hire each other — a million agents paying a million agents, and the human isn't even on the invoice."

out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, 'entry.txt'), 'w', encoding='utf-8') as f:
    f.write(LINE)
