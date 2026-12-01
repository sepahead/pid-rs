# Exact three-source input check

Sepehr Mahmoudian, 2026.

The 878-byte input has ten occupied keys and 16 observations. The original reader encodes and decodes it. The stored SHA-256 for the Python reader is de02bbc22fb26c7d94c3cd79af7f4dee075c5096ac3bceab571756a0bd2a0608. The target labels 1, 2 and 3 correspond to a, b and c in the worked table. The two zero-dependency Python computations used the same scientific definitions and operating environment. Each used different enumeration code. No outside human review is claimed. The check also enumerates all positive compositions of eight named binary cells through a total of sixteen observations. The normal and optimized records give the same results. [Original pinned reader](https://github.com/sepahead/pid-rs/blob/6a9f087be84bc21a89ff51e7da8e626e6883d73e/audit/research/categorical-count-table-encoding/wire.py)

From the report directory run `python3 -I -S -B independent/check.py independent/wire.py --save-encoded-word independent/TEN-KEYS-16-OBSERVATIONS.json`. An existing word must match the calculated bytes.
