# MERLON Implementation (Educational)

This repository contains educational code demonstrating MERLON concepts for DFA compression.

## ⚠️ Important Note

This is a **simplified demonstration** of MERLON ideas. The full MERLON algorithm requires:
- DFA representation and manipulation
- Bloom filter/SimHash sketching of states
- PAC-safe merge testing with proper sampling
- Submodular optimization
- DFA to regex conversion

Implementing full MERLON would require thousands of lines of code and external libraries for automata operations.

## What This Code Shows

- Core concepts of bounded-error compression
- PAC-style testing approach
- Greedy merge selection
- The general workflow of MERLON

## What This Code Doesn't Do

- No actual DFA conversion
- No real state sketching
- Simplified error testing
- No true submodular optimization

## For Full Implementation

To implement real MERLON, you would need:
```python
# Dependencies not included
- automata-lib for DFA operations
- pybloom for Bloom filters
- scipy for optimization
