#!/usr/bin/env bash
# Runs every example and prints its output (used for the blog)
for f in p1_wraps.py p1b_typed.py p2_timer.py p3_retry.py p4b_nocache.py p4_cache.py p5_validate.py p6_registry.py p7_async.py p8_stacking.py p9_class_stateful.py; do echo "=== $f"; python3 "$f"; done
