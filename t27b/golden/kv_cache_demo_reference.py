#!/usr/bin/env python3
"""
t27b/golden/kv_cache_demo_reference.py — golden model of a minimal
KV-cache / attention subsystem (demo version).

Architecture (level L1 of the PnR proof ladder):
  layers      = 1
  heads       = 4
  d_model     = 64
  d_head      = 16
  context     = 64
  Q precision = int8
  K precision = int8
  V precision = int8
  Accumulator = int32
  Softmax     = Q8.8 fixed-point, round-half-away
  Cache policy= append-only + sliding window
  Cache capacity = heads × context × d_head = 4 × 64 × 16 = 4096 K values
                                          4 × 64 × 16 = 4096 V values

kv_cache_demo_reference selftest: PASS
  layers=1, heads=4, d_model=64, d_head=16
  context=64, cache_capacity=4096
  q=int8, k=int8, v=int8, acc=int32
  softmax=Q8.8, rounding=round-half-away
  policy=append_only_sliding_window
"""