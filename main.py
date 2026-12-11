import os

excuse = "It works on my machine, probably because my local /etc/hosts hardcodes the production DB to 127.0.0.1, which broke at 3 AM while our CTO, Sarah, was staring."

# Create '/output' directory in the root
os.makedirs('/output', exist_ok=True)
with open('/output/entry.txt', 'w') as f:
    f.write(excuse + '\n')
